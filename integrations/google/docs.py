"""Google Docs operations: create, read, update, and share documents."""

from .auth import get_docs_service, get_drive_service


def create_document(title: str) -> dict:
    """Create a new Google Doc and return its metadata (id, title, URL)."""
    service = get_docs_service()
    doc = service.documents().create(body={"title": title}).execute()
    return {
        "id": doc["documentId"],
        "title": doc["title"],
        "url": f"https://docs.google.com/document/d/{doc['documentId']}/edit",
    }


def get_document(document_id: str) -> dict:
    """Retrieve a Google Doc's full content."""
    service = get_docs_service()
    return service.documents().get(documentId=document_id).execute()


def get_document_text(document_id: str) -> str:
    """Extract plain text from a Google Doc."""
    doc = get_document(document_id)
    text_parts = []
    for element in doc.get("body", {}).get("content", []):
        paragraph = element.get("paragraph")
        if paragraph:
            for run in paragraph.get("elements", []):
                text_run = run.get("textRun")
                if text_run:
                    text_parts.append(text_run["content"])
    return "".join(text_parts)


def append_text(document_id: str, text: str) -> dict:
    """Append text to the end of a Google Doc."""
    service = get_docs_service()
    requests = [{"insertText": {"location": {"index": 1}, "text": text}}]
    return (
        service.documents()
        .batchUpdate(documentId=document_id, body={"requests": requests})
        .execute()
    )


def replace_text(document_id: str, old_text: str, new_text: str) -> dict:
    """Find and replace text in a Google Doc."""
    service = get_docs_service()
    requests = [
        {
            "replaceAllText": {
                "containsText": {"text": old_text, "matchCase": True},
                "replaceText": new_text,
            }
        }
    ]
    return (
        service.documents()
        .batchUpdate(documentId=document_id, body={"requests": requests})
        .execute()
    )


def insert_text_at(document_id: str, index: int, text: str) -> dict:
    """Insert text at a specific index in a Google Doc."""
    service = get_docs_service()
    requests = [{"insertText": {"location": {"index": index}, "text": text}}]
    return (
        service.documents()
        .batchUpdate(documentId=document_id, body={"requests": requests})
        .execute()
    )


def share_document(document_id: str, email: str, role: str = "writer") -> dict:
    """Share a Google Doc with another user. role: 'reader', 'writer', or 'commenter'."""
    drive = get_drive_service()
    permission = {"type": "user", "role": role, "emailAddress": email}
    return (
        drive.permissions()
        .create(fileId=document_id, body=permission, sendNotificationEmail=True)
        .execute()
    )


def list_documents(query: str = None, max_results: int = 20) -> list:
    """List Google Docs, optionally filtered by a search query."""
    drive = get_drive_service()
    q = "mimeType='application/vnd.google-apps.document'"
    if query:
        q += f" and name contains '{query}'"
    results = drive.files().list(
        q=q, pageSize=max_results, fields="files(id, name, modifiedTime, webViewLink)"
    ).execute()
    return results.get("files", [])
