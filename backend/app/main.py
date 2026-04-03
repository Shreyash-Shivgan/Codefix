from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routes import problems

# Create all database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="CodeFix Arena API", version="1.0.0")

# Add CORS middleware for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(problems.router, prefix="/api")


@app.get("/")
def read_root():
    return {"message": "Welcome to CodeFix Arena API"}
