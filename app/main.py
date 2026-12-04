from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import APP_NAME
from app.api.routes import router

app = FastAPI(
    title=APP_NAME,
    description="AI-powered Resume Analysis Application",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

@app.get("/")
def home():
    return {
        "message": "Welcome to AI Resume Analyzer",
        "status": "Running"
    }

@app.get("/health")
def health_check():
    return {"status": "Healthy"}
