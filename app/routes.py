from fastapi import APIRouter

from app.models import ResearchRequest
from app.graph import run_graph

router = APIRouter()


@router.get("/")
def home():
    return {
        "message": "Multi-Agent Research Assistant API is running."
    }

@router.post("/research")
def research(request: ResearchRequest):

    result = run_graph(
        request.question
    )

    return result