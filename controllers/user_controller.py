from typing import Optional

from fastapi import HTTPException, status
from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from core.security import get_password_hash
from models.user import User, UserType
from schemas.user import UserListResponse, UserUpdate


def get_pagination(page: int, size: int) -> tuple[int, int]:
    safe_page = max(page, 1)
    safe_size = min(max(size, 1), 100)
    offset = (safe_page - 1) * safe_size
    return offset, safe_size


def list_users(
    db: Session,
    page: int,
    size: int,
    age: Optional[int] = None,
    city: Optional[str] = None,
    user_type: Optional[UserType] = None,
    name: Optional[str] = None,
) -> UserListResponse:
    base_query = select(User)
    count_query = select(func.count()).select_from(User)

    if age is not None:
        base_query = base_query.where(User.age == age)
        count_query = count_query.where(User.age == age)

    if city:
        base_query = base_query.where(User.city.ilike(f"%{city.strip()}%"))
        count_query = count_query.where(User.city.ilike(f"%{city.strip()}%"))

    if user_type:
        base_query = base_query.where(User.type == user_type)
        count_query = count_query.where(User.type == user_type)

    if name:
        name_filter = or_(
            User.first_name.ilike(f"%{name.strip()}%"),
            User.last_name.ilike(f"%{name.strip()}%"),
        )
        base_query = base_query.where(name_filter)
        count_query = count_query.where(name_filter)

    offset, limit = get_pagination(page=page, size=size)
    users = db.scalars(base_query.order_by(User.id).offset(offset).limit(limit)).all()
    total = db.scalar(count_query) or 0

    return UserListResponse(items=users, total=total, page=page, size=limit)


def update_user(db: Session, user_id: int, payload: UserUpdate) -> User:
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    updates = payload.model_dump(exclude_unset=True)

    if "email" in updates:
        existing = db.scalar(select(User).where(User.email == updates["email"], User.id != user_id))
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email is already registered",
            )

    if "password" in updates:
        user.hashed_password = get_password_hash(updates.pop("password"))

    for key, value in updates.items():
        setattr(user, key, value)

    db.commit()
    db.refresh(user)
    return user


def delete_user(db: Session, user_id: int) -> None:
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    db.delete(user)
    db.commit()
