# CodeFix Arena - MVP (Phase 1)

A full-stack web application for practicing code debugging and modification challenges.

**Tech Stack**: Next.js 16 | FastAPI | PostgreSQL | Python 3.11 | TypeScript 5

## 🎯 Overview

CodeFix Arena is a developer-focused platform that simulates **real-world coding tasks**. Instead of writing code from scratch, users:

1. **View** code challenges
2. **Debug** or modify existing code  
3. **Submit** solutions
4. **Receive** instant feedback

## 📦 Features (MVP)

✅ 8 pre-loaded practice challenges  
✅ Professional code editor (Monaco Editor)  
✅ Instant code validation with test cases  
✅ Dark monochrome UI for developer focus  
✅ Support for Python functions only  
✅ No authentication (MVP simplicity)  

## 🚀 Quick Start

### Prerequisites

- **Python 3.9+**
- **Node.js 16+**
- **PostgreSQL 12+** (running on localhost)

### 1. Database Setup

Create PostgreSQL database:

```bash
psql -U postgres
CREATE DATABASE Codefix;
```

**Connection**: `postgresql://postgres:shreyash@localhost:5432/Codefix`

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Seed sample data
python seed.py

# Start server
venv\Scripts\python -m uvicorn app.main:app --reload
```

Server: `http://localhost:8000`  
API Docs: `http://localhost:8000/docs`

### 3. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install
npm install @monaco-editor/react

# Start development server
npm run dev
```

App: `http://localhost:3000`

## 📚 API Endpoints

### `GET /api/problems`
Returns all problems

### `GET /api/problems/{id}`
Returns a specific problem

### `POST /api/submit`
Validates submitted code

Response:
```json
{
  "status": "passed|failed|error",
  "message": "...",
  "output": "..."
}
```

## 📝 Project Setup

For detailed setup instructions, see [SETUP.md](SETUP.md)

## 🏗️ Structure

```
├── backend/          # FastAPI + PostgreSQL
│   ├── app/
│   │   ├── main.py
│   │   ├── database.py
│   │   ├── models/
│   │   ├── routes/
│   │   └── services/
│   └── seed.py
├── frontend/         # Next.js + Monaco
│   └── src/
│       ├── app/
│       └── components/
```

## 🚧 MVP Scope

8 challenge types focused on Python functions:
- Bug fixing
- Code modification  
- Output correction

---

**Phase 1**: Core platform with basic functionality  
**Future**: Authentication, leaderboards, multi-language support

## ✅ MVP Features

- Problem listing API
- Basic code editor
- Submission validation (placeholder)

## 🔮 Future Phases

- User authentication
- PostgreSQL database
- AI hints
- Multi-language support