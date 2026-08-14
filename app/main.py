from fastapi import FastAPI

from app.routes import router

app = FastAPI(
    title="Multi-Agent Research Assistant",
    description="LangGraph based AI Research Assistant using Ollama",
    version="1.0.0",
)

app.include_router(router)