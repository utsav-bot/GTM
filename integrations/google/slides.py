"""Google Slides operations: create, read, update, and manage presentations."""

from .auth import get_slides_service, get_drive_service


def create_presentation(title: str) -> dict:
    """Create a new Google Slides presentation."""
    service = get_slides_service()
    presentation = service.presentations().create(body={"title": title}).execute()
    return {
        "id": presentation["presentationId"],
        "title": presentation["title"],
        "url": f"https://docs.google.com/presentation/d/{presentation['presentationId']}/edit",
    }


def get_presentation(presentation_id: str) -> dict:
    """Get full presentation metadata including all slides."""
    service = get_slides_service()
    return service.presentations().get(presentationId=presentation_id).execute()


def get_slide_ids(presentation_id: str) -> list[str]:
    """Return a list of slide object IDs in order."""
    pres = get_presentation(presentation_id)
    return [slide["objectId"] for slide in pres.get("slides", [])]


def add_slide(
    presentation_id: str,
    layout: str = "BLANK",
    insertion_index: int = None,
) -> dict:
    """Add a new slide. layout: BLANK, TITLE, TITLE_AND_BODY, etc."""
    service = get_slides_service()
    request = {
        "createSlide": {
            "slideLayoutReference": {"predefinedLayout": layout},
        }
    }
    if insertion_index is not None:
        request["createSlide"]["insertionIndex"] = insertion_index
    return (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body={"requests": [request]})
        .execute()
    )


def add_text_to_slide(
    presentation_id: str,
    slide_object_id: str,
    text: str,
    shape_id: str = None,
) -> dict:
    """Insert text into an existing text box on a slide.
    If shape_id is None, inserts into the first text placeholder found.
    """
    if shape_id is None:
        pres = get_presentation(presentation_id)
        for slide in pres.get("slides", []):
            if slide["objectId"] == slide_object_id:
                for element in slide.get("pageElements", []):
                    if "shape" in element and "text" in element.get("shape", {}):
                        shape_id = element["objectId"]
                        break
                    if "shape" in element and element["shape"].get("shapeType") in (
                        "TEXT_BOX", "RECTANGLE",
                    ):
                        shape_id = element["objectId"]
                        break
                break
        if shape_id is None:
            raise ValueError(f"No text placeholder found on slide {slide_object_id}")

    service = get_slides_service()
    requests = [
        {"insertText": {"objectId": shape_id, "text": text, "insertionIndex": 0}}
    ]
    return (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body={"requests": requests})
        .execute()
    )


def add_text_box(
    presentation_id: str,
    slide_object_id: str,
    text: str,
    left: float = 100,
    top: float = 100,
    width: float = 400,
    height: float = 50,
    element_id: str = None,
) -> dict:
    """Create a new text box on a slide with the given text. Dimensions in points."""
    import uuid

    service = get_slides_service()
    box_id = element_id or f"textbox_{uuid.uuid4().hex[:8]}"

    requests = [
        {
            "createShape": {
                "objectId": box_id,
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": slide_object_id,
                    "size": {
                        "width": {"magnitude": width, "unit": "PT"},
                        "height": {"magnitude": height, "unit": "PT"},
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": left,
                        "translateY": top,
                        "unit": "PT",
                    },
                },
            }
        },
        {
            "insertText": {
                "objectId": box_id,
                "text": text,
                "insertionIndex": 0,
            }
        },
    ]
    return (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body={"requests": requests})
        .execute()
    )


def replace_text_in_presentation(
    presentation_id: str, old_text: str, new_text: str
) -> dict:
    """Find and replace text across all slides in a presentation."""
    service = get_slides_service()
    requests = [
        {
            "replaceAllText": {
                "containsText": {"text": old_text, "matchCase": True},
                "replaceText": new_text,
            }
        }
    ]
    return (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body={"requests": requests})
        .execute()
    )


def delete_slide(presentation_id: str, slide_object_id: str) -> dict:
    """Delete a slide by its object ID."""
    service = get_slides_service()
    requests = [{"deleteObject": {"objectId": slide_object_id}}]
    return (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body={"requests": requests})
        .execute()
    )


def share_presentation(
    presentation_id: str, email: str, role: str = "writer"
) -> dict:
    """Share a presentation with another user."""
    drive = get_drive_service()
    permission = {"type": "user", "role": role, "emailAddress": email}
    return (
        drive.permissions()
        .create(fileId=presentation_id, body=permission, sendNotificationEmail=True)
        .execute()
    )


def list_presentations(query: str = None, max_results: int = 20) -> list:
    """List Google Slides presentations, optionally filtered by search query."""
    drive = get_drive_service()
    q = "mimeType='application/vnd.google-apps.presentation'"
    if query:
        q += f" and name contains '{query}'"
    results = drive.files().list(
        q=q, pageSize=max_results, fields="files(id, name, modifiedTime, webViewLink)"
    ).execute()
    return results.get("files", [])
