from typing import Optional

from fastapi import APIRouter, Depends, Query, Response, status
from sqlalchemy.orm import Session

from controllers.user_controller import delete_user, list_users, update_user
from core.deps import get_current_admin
from db import get_db
from models.user import UserType
from schemas.user import UserListResponse, UserResponse, UserUpdate

router = APIRouter(prefix="/users", tags=["Users"], dependencies=[Depends(get_current_admin)])


@router.get("", response_model=UserListResponse, status_code=status.HTTP_200_OK)
def get_users(
    page: int = Query(default=1, ge=1),
    size: int = Query(default=10, ge=1, le=100),
    age: Optional[int] = Query(default=None, gt=0),
    city: Optional[str] = Query(default=None),
    user_type: Optional[UserType] = Query(default=None, alias="type"),
    name: Optional[str] = Query(default=None),
    db: Session = Depends(get_db),
) -> UserListResponse:
    return list_users(
        db=db,
        page=page,
        size=size,
        age=age,
        city=city,
        user_type=user_type,
        name=name,
    )


@router.put("/{user_id}", response_model=UserResponse, status_code=status.HTTP_200_OK)
def edit_user(user_id: int, payload: UserUpdate, db: Session = Depends(get_db)) -> UserResponse:
    return update_user(db=db, user_id=user_id, payload=payload)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_user(user_id: int, db: Session = Depends(get_db)) -> Response:
    delete_user(db=db, user_id=user_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
