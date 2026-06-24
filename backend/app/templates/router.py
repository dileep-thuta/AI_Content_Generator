from fastapi import APIRouter
from app.templates.service import get_all_templates

router = APIRouter(
    prefix="/templates",
    tags=["Templates"]
)


@router.get("/")
def templates():
    return get_all_templates()