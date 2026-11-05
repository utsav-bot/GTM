"""
Convert a Markdown file to a styled Google Doc via HTML import.

Approach:
  1. Convert Markdown → HTML with CSS (from external file or built-in fallback)
  2. Upload HTML to Google Drive as a Google Doc (single API call — no rate-limit issues)
  3. Apply named-style defaults via one Docs API batchUpdate

Usage:
    python -m integrations.google.markdown_to_doc <markdown_file> [--title "Doc Title"] [--css style.css]
"""

import os
import re
import argparse
import markdown
from googleapiclient.http import MediaInMemoryUpload
from .auth import get_docs_service, get_drive_service


# ── CSS Variable Resolution ──────────────────────────────────────────────────

def _resolve_css_variables(css_text):
    """Resolve CSS custom properties (var(--x)) to their literal values.

    Google Docs HTML import doesn't support CSS variables, so we inline them.
    Also strips selectors/blocks that Google Docs can't render (pseudo-elements,
    :hover, @media, transitions).
    """
    variables = {}
    root_match = re.search(r':root\s*\{([^}]+)\}', css_text)
    if root_match:
        for m in re.finditer(r'--([\w-]+)\s*:\s*([^;]+);', root_match.group(1)):
            variables[m.group(1)] = m.group(2).strip()
        css_text = css_text[:root_match.start()] + css_text[root_match.end():]

    def _replace_var(m):
        name = m.group(1)
        return variables.get(name, m.group(0))

    css_text = re.sub(r'var\(--([\w-]+)\)', _replace_var, css_text)

    # Strip blocks Google Docs ignores: :hover, ::marker, @media, transition
    css_text = re.sub(r'[^{}]*:hover\s*\{[^}]*\}', '', css_text)
    css_text = re.sub(r'[^{}]*::marker\s*\{[^}]*\}', '', css_text)
    css_text = re.sub(r'@media\s+print\s*\{[^}]*(\{[^}]*\}[^}]*)*\}', '', css_text)
    css_text = re.sub(r'\btransition:[^;]+;', '', css_text)

    return css_text.strip()


def load_css(css_path):
    """Load a CSS file and resolve any CSS variables for Google Docs compatibility."""
    with open(css_path, "r", encoding="utf-8") as f:
        raw = f.read()
    return _resolve_css_variables(raw)


# ── Built-in Fallback CSS ────────────────────────────────────────────────────

FALLBACK_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700&family=Source+Sans+Pro:ital,wght@0,400;0,600;1,400&family=Roboto+Mono&display=swap');

body {
    font-family: 'Source Sans Pro', Arial, sans-serif;
    font-size: 11pt;
    color: #333333;
    line-height: 1.4;
    margin: 0;
    padding: 0;
}

h1 {
    font-family: 'Montserrat', Arial, sans-serif;
    font-size: 24pt;
    font-weight: 700;
    color: #1B2A4A;
    margin-top: 0;
    margin-bottom: 8pt;
    line-height: 1.15;
}

h2 {
    font-family: 'Montserrat', Arial, sans-serif;
    font-size: 18pt;
    font-weight: 600;
    color: #1B2A4A;
    margin-top: 24pt;
    margin-bottom: 6pt;
    line-height: 1.15;
}

h3 {
    font-family: 'Montserrat', Arial, sans-serif;
    font-size: 14pt;
    font-weight: 500;
    color: #2E5EAA;
    margin-top: 16pt;
    margin-bottom: 6pt;
    line-height: 1.15;
}

h4 {
    font-family: 'Montserrat', Arial, sans-serif;
    font-size: 12pt;
    font-weight: 500;
    color: #2E5EAA;
    margin-top: 12pt;
    margin-bottom: 4pt;
    line-height: 1.15;
}

p { margin-top: 0; margin-bottom: 8pt; }
ul, ol { margin-top: 4pt; margin-bottom: 8pt; padding-left: 24pt; }
li { margin-bottom: 3pt; }

table { border-collapse: collapse; width: 100%; margin-top: 8pt; margin-bottom: 12pt; font-size: 10pt; }
th { background-color: #E8EDF3; color: #1B2A4A; font-weight: 600; text-align: left; padding: 6px 8px; border: 1px solid #D0D5DD; }
td { color: #333333; padding: 5px 8px; border: 1px solid #D0D5DD; }
tr:nth-child(even) td { background-color: #F5F7FA; }

code { font-family: 'Roboto Mono', 'Courier New', monospace; font-size: 9.5pt; background-color: #F4F4F4; padding: 1px 4px; border-radius: 3px; }
pre { background-color: #F4F4F4; border-left: 3px solid #2E5EAA; padding: 10px 14px; margin: 8pt 0 12pt 0; overflow-x: auto; line-height: 1.3; }
pre code { background-color: transparent; padding: 0; }

hr { border: none; border-top: 1px solid #D0D5DD; margin: 16pt 0; }
strong { font-weight: 600; }
em { font-style: italic; }
"""


# ── Markdown → HTML ──────────────────────────────────────────────────────────

def md_to_styled_html(md_text, title, css=None):
    """Convert markdown text to a full HTML document with the given CSS."""
    if css is None:
        css = FALLBACK_CSS

    html_body = markdown.markdown(
        md_text,
        extensions=["tables", "fenced_code", "nl2br", "sane_lists"],
    )

    html_body = re.sub(
        r'\[ \]',
        '<span style="font-family: monospace; font-size: 10pt;">☐</span>',
        html_body
    )
    html_body = re.sub(
        r'\[x\]',
        '<span style="font-family: monospace; font-size: 10pt;">☑</span>',
        html_body,
        flags=re.IGNORECASE,
    )

    full_html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>{title}</title>
<style>
{css}
</style>
</head>
<body>
{html_body}
</body>
</html>"""

    return full_html


# ── Upload to Google Drive as Google Doc ─────────────────────────────────────

def upload_html_as_doc(html_content, title):
    """Upload HTML to Google Drive, converting to a Google Doc. Returns doc metadata."""
    drive = get_drive_service()

    file_metadata = {
        "name": title,
        "mimeType": "application/vnd.google-apps.document",
    }

    media = MediaInMemoryUpload(
        html_content.encode("utf-8"),
        mimetype="text/html",
        resumable=True,
    )

    file = drive.files().create(
        body=file_metadata,
        media_body=media,
        fields="id,name,webViewLink",
    ).execute()

    return {
        "id": file["id"],
        "title": file["name"],
        "url": file.get("webViewLink", f"https://docs.google.com/document/d/{file['id']}/edit"),
    }


# ── Optional: apply named-style defaults ─────────────────────────────────────

def _rgb(r, g, b):
    return {"red": r / 255, "green": g / 255, "blue": b / 255}

def apply_named_styles(doc_id):
    """Set document-wide named style defaults for consistent heading/body styles."""
    service = get_docs_service()

    navy_rgb = _rgb(27, 42, 74)
    steel_rgb = _rgb(46, 94, 170)
    charcoal_rgb = _rgb(51, 51, 51)

    margin_req = {
        "updateDocumentStyle": {
            "documentStyle": {
                "marginTop": {"magnitude": 72, "unit": "PT"},
                "marginBottom": {"magnitude": 72, "unit": "PT"},
                "marginLeft": {"magnitude": 72, "unit": "PT"},
                "marginRight": {"magnitude": 72, "unit": "PT"},
            },
            "fields": "marginTop,marginBottom,marginLeft,marginRight",
        }
    }

    service.documents().batchUpdate(
        documentId=doc_id, body={"requests": [margin_req]}
    ).execute()


# ── Main pipeline ────────────────────────────────────────────────────────────

def markdown_to_google_doc(md_path, title=None, css_path=None):
    """Convert a markdown file to a styled Google Doc."""
    with open(md_path, "r", encoding="utf-8") as f:
        md_text = f.read()

    if title is None:
        first_line = md_text.split("\n", 1)[0]
        title = re.sub(r"^#+\s*", "", first_line).strip() or "Untitled Document"

    css = None
    if css_path:
        css_path = os.path.abspath(css_path)
        print(f"CSS: {css_path}")
        css = load_css(css_path)

    print(f"Converting: {md_path}")
    print(f"Title: {title}")

    html = md_to_styled_html(md_text, title, css=css)
    print(f"Step 1: Generated {len(html)} bytes of styled HTML")

    print("Step 2: Uploading to Google Drive...")
    result = upload_html_as_doc(html, title)
    print(f"Step 2: Created document")
    print(f"  URL: {result['url']}")

    print("Step 3: Applying named style defaults...")
    apply_named_styles(result["id"])
    print("Step 3: Done")

    print(f"\nDocument ready: {result['url']}")
    return result


# ── CLI ──────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Convert Markdown to a styled Google Doc")
    parser.add_argument("markdown_file", help="Path to the .md file")
    parser.add_argument("--title", help="Document title (default: first heading)")
    parser.add_argument("--css", help="Path to a CSS file (default: built-in BuildWright style)")
    args = parser.parse_args()

    result = markdown_to_google_doc(args.markdown_file, args.title, css_path=args.css)
    print(f"\nDocument ID: {result['id']}")


if __name__ == "__main__":
    main()
