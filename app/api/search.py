from fastapi import APIRouter
from app.services.retriever import search_medicine

router = APIRouter()

@router.get("/search")
def search(query: str):
    return {
        "query": query,
        "results": search_medicine(query)
    }
