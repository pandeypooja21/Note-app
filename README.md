# Note App

A full-stack note-taking application built with React frontend and FastAPI backend.

## Features

- ✅ Create, Read, Update, Delete (CRUD) notes
- ✅ Clean and intuitive user interface
- ✅ RESTful API design
- 🔄 Prepared for AI/RAG integration (future feature)

## Tech Stack

- **Frontend**: React with modern hooks
- **Backend**: FastAPI (Python)
- **Database**: SQLite (easily switchable to MongoDB/PostgreSQL)
- **Styling**: CSS with modern design

## Project Structure

```
note-app/
├── frontend/          # React application
├── backend/           # FastAPI application
└── README.md
```

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   # source venv/bin/activate  # On macOS/Linux
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the FastAPI server:
   ```bash
   uvicorn main:app --reload
   ```

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm start
   ```

## API Endpoints

- `GET /notes` - Get all notes
- `POST /notes` - Create a new note
- `GET /notes/{id}` - Get a specific note
- `PUT /notes/{id}` - Update a note
- `DELETE /notes/{id}` - Delete a note

## Future Enhancements

- AI-powered note suggestions
- RAG (Retrieval-Augmented Generation) for intelligent note search
- User authentication
- Note categories and tags
- Rich text editing
