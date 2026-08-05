from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api import upload_router, evaluate_router, config_router
from api.projects import router as projects_router
from api.repository import router as repository_router
import database
import os

app = FastAPI(
    title="AI Project Evaluator",
    description="Multi-agent AI system for evaluating software project requirements",
    version="1.0.0"
)

# Initialize database
database.init_db()

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(upload_router)
app.include_router(evaluate_router)
app.include_router(config_router)
app.include_router(projects_router)
app.include_router(repository_router)

@app.get("/")
async def root():
    return {
        "message": "AI Project Evaluator API",
        "version": "1.0.0",
        "endpoints": {
            "upload": "/upload/document",
            "evaluate": "/evaluate/project",
            "evaluate_with_rag": "/evaluate/project-with-rag",
            "config": "/config/agents",
            "projects": "/projects",
            "repository": "/repository/parse"
        }
    }

@app.get("/health")
async def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host=host, port=port)
