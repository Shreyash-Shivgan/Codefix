# CodeFix Arena MVP - Setup Guide

## Overview
Complete full-stack web application for practicing code debugging and modification challenges.

## Prerequisites
- Python 3.9+
- Node.js 16+
- PostgreSQL 12+ (running locally)

## Database Setup

### 1. Create PostgreSQL Database

```
psql -U postgres

CREATE DATABASE Codefix;
```

Connection string: `postgresql://postgres:shreyash@localhost:5432/Codefix`

### 2. Create Tables

```sql
CREATE TABLE problems (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    code_snippet TEXT NOT NULL,
    expected_output TEXT NOT NULL,
    function_name VARCHAR(255) NOT NULL
);
```

## Backend Setup

### 1. Install Dependencies

```
cd backend
python -m venv venv
venv\Scripts\activate  # on Windows
pip install -r requirements.txt
```

### 2. Seed Sample Data

```
python seed.py
```

### 3. Start FastAPI Server

```
cd backend
venv\Scripts\python -m uvicorn app.main:app --reload
```

Server runs on: `http://localhost:8000`
API docs: `http://localhost:8000/docs`

## Frontend Setup

### 1. Install Dependencies

```
cd frontend
npm install
npm install @monaco-editor/react
```

### 2. Start Development Server

```
npm run dev
```

App runs on: `http://localhost:3000`

## API Endpoints

### GET /api/problems
Returns list of all problems

**Response:**
```json
[
  {
    "id": 1,
    "title": "Fix the Addition Function",
    "description": "...",
    "code_snippet": "...",
    "expected_output": "15",
    "function_name": "add"
  }
]
```

### GET /api/problems/{id}
Returns a single problem

### POST /api/submit
Submits and validates code

**Request:**
```json
{
  "problem_id": 1,
  "user_code": "def add(a, b):\n    return a + b"
}
```

**Response:**
```json
{
  "status": "passed",
  "message": "Solution is correct!",
  "output": "15"
}
```

## Key Features

- **8 Sample Problems**: Bug fixing, code modification, feature addition
- **Monaco Editor**: Professional code editor in the browser
- **Instant Validation**: Real-time code execution and result display
- **Dark Theme**: Monochrome UI for developer focus
- **No Authentication**: MVP focuses on core functionality
- **Python Only**: Single-language support for MVP

## Project Structure

```
CodeFix Arena/
├── backend/
│   ├── app/
│   │   ├── main.py           # FastAPI app setup
│   │   ├── database.py        # DB configuration
│   │   ├── schemas.py         # Pydantic models
│   │   ├── models/
│   │   │   └── __init__.py    # SQLAlchemy models
│   │   ├── routes/
│   │   │   └── problems.py    # API endpoints
│   │   └── services/
│   │       └── code_executor.py  # Code execution logic
│   ├── seed.py                # Sample data script
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── page.tsx       # Home page
│   │   │   ├── problem/
│   │   │   │   └── [id]/
│   │   │   │       └── page.tsx  # Problem detail
│   │   │   └── layout.tsx
│   │   └── components/
│   │       └── MonacoEditor.tsx
│   └── package.json
```

## Troubleshooting

### Database Connection Error
- Verify PostgreSQL is running: `psql -U postgres`
- Check connection string in `backend/app/database.py`
- Ensure database `Codefix` exists

### Monaco Editor Not Loading
- Install package: `npm install @monaco-editor/react`
- Clear `.next` folder and rebuild: `npm run build`

### Code Execution Errors
- Check Python syntax with: `python -m py_compile`
- Review error message in submission response

## Testing

Visit `http://localhost:3000` and:
1. Browse problems on home page
2. Click a problem to open editor
3. Modify code and click "Submit"
4. View result (passed/failed/error)

## Future Enhancements

- User authentication and leaderboards
- PostgreSQL support (currently SQLite compatible)
- Multi-language support  
- AI-generated hints
- Company challenge marketplace

---

Built with Next.js, FastAPI, and PostgreSQL for Phase 1 MVP of CodeFix Arena.
