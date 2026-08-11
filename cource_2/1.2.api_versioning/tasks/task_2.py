from fastapi import FastAPI, APIRouter, Header, HTTPException, Depends, Path

app = FastAPI()


def get_api_version(
    api_version: str | None = Header(default=None, alias="X-API-Version"),
):
    if api_version == "v1":
        return "v1"
    elif api_version == "v2":
        return "v2"
    raise HTTPException(status_code=400, detail="Invalid or missing API version")


router = APIRouter(prefix="/notes")


@router.get("/")
async def get_notes(version: str = Depends(get_api_version)):
    if version == "v1":
        return "Notes in v1: Note 1, Note 2"
    else:  # v2
        return "Notes in v2: Note 1 (draft), Note 2 (published)"


@router.get("/{note_id}")
async def get_note(note_id: int, version: str = Depends(get_api_version)):
    if note_id <= 0:
        raise HTTPException(status_code=400, detail="Invalid note ID")
    if version == "v1":
        return f"Note {note_id} in v1"
    else:  # v2
        return f"Note {note_id} in v2 with status: draft"


@router.get("/count")
async def get_notes_count(version: str = Depends(get_api_version)):
    if version == "v1":
        raise HTTPException(status_code=400, detail="Invalid or missing API version")
    else:  # v2
        return "Total notes in v2: 2"


app.include_router(router, prefix="/api")
