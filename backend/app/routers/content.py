from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.auth.current_user import get_current_user
from app.services.content_service import get_history
from app.schemas.content import HistoryResponse

from app.schemas.content import (
    ContentRequest,
    ContentResponse
)

from app.ai.generator import generate_text
from app.ai.prompts import build_prompt

router = APIRouter(
    prefix="/content",
    tags=["AI Content"]
)


@router.post(
    "/generate",
    response_model=ContentResponse
)
def generate_content(request: ContentRequest):

    prompt = build_prompt(
        request.content_type,
        request.topic,
        request.keywords,
        request.tone,
        request.word_count
    )

    result = generate_text(prompt)

    return {
        "generated_content": result
    }

@router.get(
    "/history",
    response_model=list[HistoryResponse]
)
def history(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_history(
        db,
        current_user.id
    )