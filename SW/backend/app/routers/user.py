from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.core.security import get_current_user

from app.database import get_db

from app.schemas.user import (
    UserUpdateInput,
    UserGetResponse
)

from app.services import user as user_service

router = APIRouter(
    prefix="/user",
    tags=["Users"],
)

@router.patch("/me", status_code=status.HTTP_200_OK)
def update_me(
    user_data: UserUpdateInput,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return user_service.update_user(db, current_user, user_data)


@router.get("/me", response_model=UserGetResponse, status_code=status.HTTP_200_OK)
def get_me(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return user_service.get_user(db, current_user)


@router.delete("/me", status_code=status.HTTP_200_OK)
def delete_me(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return user_service.delete_user(db, current_user)


@router.delete("/me/data", status_code=status.HTTP_200_OK)
def delete_me_data(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return user_service.delete_user_data(db, current_user)