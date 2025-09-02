# AI/RAG Integration Guide

This document outlines how to integrate AI and RAG (Retrieval-Augmented Generation) features into the note app.

## Current Architecture

The app is designed with AI integration in mind:

### Backend (FastAPI)
- Placeholder endpoints already exist in `main.py`:
  - `POST /notes/ai-suggest` - For AI-powered content suggestions
  - `GET /notes/search` - For semantic search using RAG

### Dependencies Ready
The `requirements.txt` already includes:
- `openai` - For OpenAI GPT integration
- `langchain` - For RAG and AI workflows
- `pymongo` - For MongoDB vector storage
- `motor` - Async MongoDB driver

## Implementation Steps

### 1. Set up Vector Database

#### Option A: Using MongoDB with Vector Search
```python
# In database.py, add vector storage
import motor.motor_asyncio
from pymongo import MongoClient

# MongoDB Atlas with vector search
MONGODB_URL = "mongodb://localhost:27017"  # or Atlas URL
client = motor.motor_asyncio.AsyncIOMotorClient(MONGODB_URL)
vector_db = client.notes_vector

# Add embedding field to Note model
class NoteVector(Base):
    __tablename__ = "note_vectors"
    id = Column(Integer, primary_key=True)
    note_id = Column(Integer, ForeignKey("notes.id"))
    embedding = Column(JSON)  # Store embedding vectors
```

#### Option B: Using Chroma or Pinecone
```python
import chromadb
# or
import pinecone

# Initialize vector database
chroma_client = chromadb.Client()
collection = chroma_client.create_collection("notes")
```

### 2. Implement Text Embeddings

```python
# Create embeddings.py
from openai import OpenAI
import numpy as np

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

async def generate_embedding(text: str):
    """Generate embeddings for text using OpenAI"""
    response = client.embeddings.create(
        model="text-embedding-ada-002",
        input=text
    )
    return response.data[0].embedding

async def store_note_embedding(note_id: int, title: str, content: str):
    """Store note embedding in vector database"""
    combined_text = f"{title} {content}"
    embedding = await generate_embedding(combined_text)
    # Store in vector DB
    pass
```

### 3. Implement Semantic Search (RAG)

```python
# Update the search endpoint in main.py
@app.get("/notes/search")
async def search_notes(query: str, limit: int = 5, db: Session = Depends(get_db)):
    # Generate embedding for search query
    query_embedding = await generate_embedding(query)
    
    # Find similar notes using vector similarity
    similar_notes = await find_similar_notes(query_embedding, limit)
    
    return {
        "query": query,
        "results": similar_notes
    }

async def find_similar_notes(query_embedding, limit: int):
    # Use cosine similarity to find similar notes
    # Implementation depends on chosen vector database
    pass
```

### 4. Implement AI Suggestions

```python
# Update the AI suggest endpoint
@app.post("/notes/ai-suggest")
async def ai_suggest_content(note_id: int, suggestion_type: str = "expand", db: Session = Depends(get_db)):
    note = crud.get_note(db, note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    
    # Use RAG to find related notes
    related_notes = await find_similar_notes(note.content, limit=3)
    
    # Generate AI suggestion using context
    prompt = f\"\"\"
    Current note: {note.title} - {note.content}
    
    Related notes context:
    {format_related_notes(related_notes)}
    
    Please suggest ways to {suggestion_type} this note.
    \"\"\"\n    
    response = client.chat.completions.create(\n        model=\"gpt-3.5-turbo\",\n        messages=[{\"role\": \"user\", \"content\": prompt}]\n    )\n    \n    return {\n        \"note_id\": note_id,\n        \"suggestion\": response.choices[0].message.content,\n        \"type\": suggestion_type\n    }\n```

### 5. Frontend Integration

Add AI features to the React frontend:

```typescript
// Add to api.ts
export const aiApi = {\n  getSuggestions: async (noteId: number): Promise<any> => {\n    const response = await api.post(`/notes/ai-suggest?note_id=${noteId}`);\n    return response.data;\n  },\n\n  searchNotes: async (query: string): Promise<any> => {\n    const response = await api.get(`/notes/search?query=${encodeURIComponent(query)}`);\n    return response.data;\n  },\n};\n```

Add UI components:
- Search bar with semantic search
- AI suggestion button in note cards
- Smart note recommendations

## Environment Variables

Add these to your `.env` file:

```bash
# OpenAI
OPENAI_API_KEY=your_openai_api_key

# MongoDB (if using)
MONGODB_URL=mongodb://localhost:27017
# or for Atlas: mongodb+srv://username:password@cluster.mongodb.net/

# Pinecone (if using)
PINECONE_API_KEY=your_pinecone_key
PINECONE_ENV=your_pinecone_environment
```

## Testing the AI Features

1. Create several notes with different topics
2. Test semantic search with related queries
3. Request AI suggestions for expanding or improving notes
4. Verify that RAG provides relevant context

## Performance Considerations

1. **Caching**: Cache embeddings to avoid regenerating
2. **Batch Processing**: Generate embeddings in batches for better performance
3. **Indexing**: Use proper indexing in vector databases
4. **Rate Limiting**: Implement rate limiting for AI API calls

## Security Notes

1. Store API keys securely using environment variables
2. Implement proper authentication before adding AI features
3. Sanitize user inputs before sending to AI models
4. Consider implementing usage quotas for AI features
