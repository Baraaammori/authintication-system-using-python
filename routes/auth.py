from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from controllers.auth_controller import login_user, register_user
from db import get_db
from schemas.auth import LoginRequest, RegisterResponse, TokenResponse
from schemas.user import UserCreate

router = APIRouter(tags=["Authentication"])


@router.post("/register", response_model=RegisterResponse, status_code=status.HTTP_201_CREATED)
def register(payload: UserCreate, db: Session = Depends(get_db)) -> RegisterResponse:
    user = register_user(db=db, payload=payload)
    return RegisterResponse(user=user)


@router.post("/login", response_model=TokenResponse, status_code=status.HTTP_200_OK)
def login(payload: LoginRequest, db: Session = Depends(get_db)) -> TokenResponse:
    return login_user(db=db, payload=payload)
