from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
from database import create_tables, get_db
from schemas import NoteCreate, NoteUpdate, NoteResponse
import crud

# Create FastAPI app
app = FastAPI(
    title="Note App API",
    description="A simple note-taking API with CRUD operations",
    version="1.0.0"
)

# Configure CORS to allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database tables on startup
@app.on_event("startup")
def startup_event():
    create_tables()

# Root endpoint
@app.get("/")
async def root():
    return {"message": "Welcome to Note App API"}

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy"}

# CRUD Endpoints for Notes

@app.get("/notes", response_model=List[NoteResponse])
async def get_all_notes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all notes with optional pagination"""
    notes = crud.get_notes(db, skip=skip, limit=limit)
    return notes

@app.get("/notes/{note_id}", response_model=NoteResponse)
async def get_note(note_id: int, db: Session = Depends(get_db)):
    """Get a specific note by ID"""
    note = crud.get_note(db, note_id=note_id)
    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return note

@app.post("/notes", response_model=NoteResponse)
async def create_note(note: NoteCreate, db: Session = Depends(get_db)):
    """Create a new note"""
    return crud.create_note(db=db, note=note)

@app.put("/notes/{note_id}", response_model=NoteResponse)
async def update_note(note_id: int, note_update: NoteUpdate, db: Session = Depends(get_db)):
    """Update an existing note"""
    note = crud.update_note(db, note_id=note_id, note_update=note_update)
    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return note

@app.delete("/notes/{note_id}")
async def delete_note(note_id: int, db: Session = Depends(get_db)):
    """Delete a note"""
    success = crud.delete_note(db, note_id=note_id)
    if not success:
        raise HTTPException(status_code=404, detail="Note not found")
    return {"message": "Note deleted successfully"}

# Future AI/RAG endpoints (placeholder)
@app.post("/notes/ai-suggest")
async def ai_suggest_content(note_id: int, db: Session = Depends(get_db)):
    """Placeholder for AI-powered content suggestions"""
    # TODO: Implement AI suggestions using OpenAI/LangChain
    return {"message": "AI suggestions feature coming soon!"}

@app.get("/notes/search")
async def search_notes(query: str, db: Session = Depends(get_db)):
    """Placeholder for RAG-powered semantic search"""
    # TODO: Implement semantic search using embeddings
    return {"message": f"Semantic search for '{query}' coming soon!"}
