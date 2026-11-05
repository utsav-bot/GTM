"""
Google Workspace OAuth 2.0 authentication for srikanth@buildwright.ai.

Handles token acquisition, caching, and refresh for Docs, Sheets, Slides, and Drive APIs.
"""

import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = [
    "https://www.googleapis.com/auth/documents",
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/presentations",
    "https://www.googleapis.com/auth/drive",
]

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CREDENTIALS_FILE = os.path.join(PROJECT_ROOT, "credentials.json")
TOKEN_FILE = os.path.join(PROJECT_ROOT, "token.json")


def get_credentials() -> Credentials:
    """Return valid Google OAuth2 credentials, prompting login if needed."""
    creds = None

    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists(CREDENTIALS_FILE):
                raise FileNotFoundError(
                    f"Missing {CREDENTIALS_FILE}. Download OAuth 2.0 Client ID JSON "
                    "from Google Cloud Console and save it as credentials.json."
                )
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0, open_browser=False)

        with open(TOKEN_FILE, "w") as token:
            token.write(creds.to_json())

    return creds


def get_docs_service():
    """Return an authenticated Google Docs API service."""
    return build("docs", "v1", credentials=get_credentials())


def get_sheets_service():
    """Return an authenticated Google Sheets API service."""
    return build("sheets", "v4", credentials=get_credentials())


def get_slides_service():
    """Return an authenticated Google Slides API service."""
    return build("slides", "v1", credentials=get_credentials())


def get_drive_service():
    """Return an authenticated Google Drive API service."""
    return build("drive", "v3", credentials=get_credentials())
