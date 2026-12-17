"""A small API for saving notes. Open /docs to try it in Swagger UI."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Notes API", description="Create, read and delete short notes.")

# Notes live in memory, so they disappear when the app restarts.
notes = {}
next_id = 1


class NoteIn(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    text: str = ""


class Note(NoteIn):
    id: int


@app.get("/health")
def health():
    """Check that the app is running."""
    return {"status": "ok"}


@app.get("/notes")
def list_notes() -> list[Note]:
    """Show all notes."""
    return list(notes.values())


@app.post("/notes", status_code=201)
def create_note(note: NoteIn) -> Note:
    """Save a new note."""
    global next_id
    saved = Note(id=next_id, **note.model_dump())
    notes[next_id] = saved
    next_id += 1
    return saved


@app.get("/notes/{note_id}")
def get_note(note_id: int) -> Note:
    """Show one note."""
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="Note not found")
    return notes[note_id]


@app.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: int) -> None:
    """Delete one note."""
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="Note not found")
    del notes[note_id]
