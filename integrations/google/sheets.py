"""Google Sheets operations: create, read, update, and manage spreadsheets."""

from .auth import get_sheets_service, get_drive_service


def create_spreadsheet(title: str, sheet_names: list[str] = None) -> dict:
    """Create a new Google Sheet. Optionally provide sheet/tab names."""
    service = get_sheets_service()
    body = {"properties": {"title": title}}
    if sheet_names:
        body["sheets"] = [
            {"properties": {"title": name}} for name in sheet_names
        ]
    spreadsheet = service.spreadsheets().create(body=body).execute()
    return {
        "id": spreadsheet["spreadsheetId"],
        "title": spreadsheet["properties"]["title"],
        "url": spreadsheet["spreadsheetUrl"],
        "sheets": [s["properties"]["title"] for s in spreadsheet["sheets"]],
    }


def get_spreadsheet(spreadsheet_id: str) -> dict:
    """Get spreadsheet metadata including sheet names."""
    service = get_sheets_service()
    return service.spreadsheets().get(spreadsheetId=spreadsheet_id).execute()


def read_range(spreadsheet_id: str, range_notation: str) -> list[list]:
    """Read values from a range (e.g., 'Sheet1!A1:D10')."""
    service = get_sheets_service()
    result = (
        service.spreadsheets()
        .values()
        .get(spreadsheetId=spreadsheet_id, range=range_notation)
        .execute()
    )
    return result.get("values", [])


def write_range(
    spreadsheet_id: str,
    range_notation: str,
    values: list[list],
    input_option: str = "USER_ENTERED",
) -> dict:
    """Write values to a range. input_option: 'RAW' or 'USER_ENTERED'."""
    service = get_sheets_service()
    body = {"values": values}
    return (
        service.spreadsheets()
        .values()
        .update(
            spreadsheetId=spreadsheet_id,
            range=range_notation,
            valueInputOption=input_option,
            body=body,
        )
        .execute()
    )


def append_rows(
    spreadsheet_id: str,
    range_notation: str,
    values: list[list],
    input_option: str = "USER_ENTERED",
) -> dict:
    """Append rows after the last row with data in a range."""
    service = get_sheets_service()
    body = {"values": values}
    return (
        service.spreadsheets()
        .values()
        .append(
            spreadsheetId=spreadsheet_id,
            range=range_notation,
            valueInputOption=input_option,
            body=body,
        )
        .execute()
    )


def clear_range(spreadsheet_id: str, range_notation: str) -> dict:
    """Clear all values in a range."""
    service = get_sheets_service()
    return (
        service.spreadsheets()
        .values()
        .clear(spreadsheetId=spreadsheet_id, range=range_notation)
        .execute()
    )


def add_sheet(spreadsheet_id: str, title: str) -> dict:
    """Add a new sheet/tab to an existing spreadsheet."""
    service = get_sheets_service()
    request = {"addSheet": {"properties": {"title": title}}}
    return (
        service.spreadsheets()
        .batchUpdate(spreadsheetId=spreadsheet_id, body={"requests": [request]})
        .execute()
    )


def share_spreadsheet(spreadsheet_id: str, email: str, role: str = "writer") -> dict:
    """Share a spreadsheet with another user."""
    drive = get_drive_service()
    permission = {"type": "user", "role": role, "emailAddress": email}
    return (
        drive.permissions()
        .create(fileId=spreadsheet_id, body=permission, sendNotificationEmail=True)
        .execute()
    )


def list_spreadsheets(query: str = None, max_results: int = 20) -> list:
    """List Google Sheets, optionally filtered by a search query."""
    drive = get_drive_service()
    q = "mimeType='application/vnd.google-apps.spreadsheet'"
    if query:
        q += f" and name contains '{query}'"
    results = drive.files().list(
        q=q, pageSize=max_results, fields="files(id, name, modifiedTime, webViewLink)"
    ).execute()
    return results.get("files", [])
