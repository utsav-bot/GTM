"""
Test connection to Google Workspace for srikanth@buildwright.ai.

Run from the project root:
    python -m integrations.google.test_connection
"""

from .auth import get_docs_service, get_sheets_service, get_slides_service, get_drive_service


def test_connection():
    print("Connecting to Google Workspace (srikanth@buildwright.ai)...\n")

    print("[1/4] Testing Google Docs API...")
    try:
        docs = get_docs_service()
        doc = docs.documents().create(body={"title": "BuildWright GTM - Connection Test"}).execute()
        doc_id = doc["documentId"]
        print(f"  OK - Created test doc: https://docs.google.com/document/d/{doc_id}/edit")
    except Exception as e:
        print(f"  FAILED - {e}")
        doc_id = None

    print("[2/4] Testing Google Sheets API...")
    try:
        sheets = get_sheets_service()
        spreadsheet = sheets.spreadsheets().create(
            body={"properties": {"title": "BuildWright GTM - Connection Test"}}
        ).execute()
        sheet_id = spreadsheet["spreadsheetId"]
        print(f"  OK - Created test sheet: {spreadsheet['spreadsheetUrl']}")
    except Exception as e:
        print(f"  FAILED - {e}")
        sheet_id = None

    print("[3/4] Testing Google Slides API...")
    try:
        slides = get_slides_service()
        presentation = slides.presentations().create(
            body={"title": "BuildWright GTM - Connection Test"}
        ).execute()
        pres_id = presentation["presentationId"]
        print(f"  OK - Created test presentation: https://docs.google.com/presentation/d/{pres_id}/edit")
    except Exception as e:
        print(f"  FAILED - {e}")
        pres_id = None

    print("[4/4] Testing Google Drive API...")
    try:
        drive = get_drive_service()
        about = drive.about().get(fields="user").execute()
        user = about["user"]
        print(f"  OK - Authenticated as: {user['displayName']} ({user['emailAddress']})")
    except Exception as e:
        print(f"  FAILED - {e}")

    print("\nCleaning up test files...")
    try:
        drive = get_drive_service()
        for file_id in [doc_id, sheet_id, pres_id]:
            if file_id:
                drive.files().delete(fileId=file_id).execute()
        print("  Cleaned up all test files.")
    except Exception as e:
        print(f"  Cleanup note: {e}")

    print("\nConnection test complete!")


if __name__ == "__main__":
    test_connection()
