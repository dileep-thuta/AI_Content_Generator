from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.auth.current_user import get_current_user
from app.schemas.user import UserResponse

from app.database.database import get_db
from app.schemas.auth import LoginRequest, Token
from app.services.user_service import authenticate_user
from app.auth.jwt_handler import create_access_token

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

@router.get(
    "/me",
    response_model=UserResponse
)
def get_me(
    current_user=Depends(get_current_user)
):
    return current_user