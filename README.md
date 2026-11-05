# BuildWright GTM

SaaS Go-To-Market toolkit powered by Cursor agent skills and Google Workspace integration.

## Project Structure

```
BuildWright_GTM/
├── .cursor/rules/              # Cursor rules (auto-applied agent guidance)
├── docs/                       # Document intake (your source materials)
│   ├── positioning/            # ICP, personas, value props
│   ├── product/                # Product specs, features, roadmaps
│   ├── competitive/            # Competitor analyses, win/loss reports
│   ├── brand/                  # Brand guidelines, tone & voice
│   ├── sales/                  # Sales playbooks, call transcripts
│   ├── customer/               # Customer feedback, interviews
│   └── market/                 # Market research, industry reports
├── gtm/                        # GTM output artifacts
│   ├── positioning/            # Messaging frameworks, ICPs
│   ├── content/                # Blog, case studies, whitepapers
│   ├── sales_enablement/       # Battle cards, objection handling, pricing
│   ├── campaigns/              # Email, landing pages, ads
│   ├── product_marketing/      # Launches, competitive analysis
│   └── customer_success/       # Onboarding, playbooks
├── integrations/               # External service integrations
│   └── google/                 # Google Workspace (Docs, Sheets, Slides, Drive)
├── skills/                     # Cursor agent skills (built from your docs)
├── templates/                  # Reusable artifact templates
├── credentials.json            # Google OAuth credentials (gitignored)
├── token.json                  # Cached OAuth token (gitignored)
└── requirements.txt            # Python dependencies
```

## Getting Started

### 1. Set Up Python Environment

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure Google Workspace

1. Create a project in [Google Cloud Console](https://console.cloud.google.com/)
2. Enable Docs, Sheets, Slides, and Drive APIs
3. Create OAuth 2.0 credentials and download as `credentials.json`
4. Test the connection:

```bash
python -m integrations.google.test_connection
```

### 3. Add Your Documents

Drop source materials into the `docs/` subfolders. See `docs/README.md` for guidance on what goes where.

### 4. Build Skills & Rules

As you add documents, ask the agent to create skills and rules:

- "Create a skill for writing blog posts using the docs in `docs/brand/` and `docs/product/`"
- "Build a rule for our messaging tone based on `docs/brand/voice-guide.md`"

Skills and rules accumulate over time, making the agent increasingly effective at your specific GTM needs.

## Workflow

```
docs/ (input) → skills/ & .cursor/rules/ (learned patterns) → gtm/ (output) → integrations/ (publish)
```

1. **Input** - Add your source documents to `docs/`
2. **Learn** - Build skills and rules from those documents
3. **Generate** - Create GTM artifacts in `gtm/` workstreams
4. **Publish** - Push to Google Workspace via `integrations/`

## Google Workspace Integration

The `integrations/google/` module provides full CRUD access:

| Module | Operations |
|--------|-----------|
| `docs.py` | Create, read, update, share Google Docs |
| `sheets.py` | Create, read, write, append to Google Sheets |
| `slides.py` | Create, add slides/text, manage presentations |
| `auth.py` | OAuth 2.0 with token caching |

```python
from integrations.google.docs import create_document, append_text
from integrations.google.sheets import create_spreadsheet, write_range
from integrations.google.slides import create_presentation, add_slide
```
