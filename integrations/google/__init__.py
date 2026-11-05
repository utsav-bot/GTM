"""Google Workspace integration for BuildWright GTM.

Provides authenticated access to Google Docs, Sheets, Slides, and Drive APIs.
"""

from .auth import (
    get_credentials,
    get_docs_service,
    get_sheets_service,
    get_slides_service,
    get_drive_service,
)

__all__ = [
    "get_credentials",
    "get_docs_service",
    "get_sheets_service",
    "get_slides_service",
    "get_drive_service",
]
