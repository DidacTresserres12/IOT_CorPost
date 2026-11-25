from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.repositories import user as user_repository
from app.schemas.user import UserUpdateInput
from app.validation.validators import (
    validate_password,
    validate_username,
)


def get_current_user_profile(current_user):
    return {
        "userid": str(current_user.id),
        "username": current_user.username,
        "email": current_user.email,
        "premium": current_user.premium,
        "consent": current_user.consent,
        "device_id": current_user.device_id,
    }


def update_user(
    db: Session,
    current_user,
    user_data: UserUpdateInput,
):
    if user_data.username is not None:
        current_user.username = validate_username(user_data.username)

    if user_data.password is not None:
        validated_password = validate_password(user_data.password)
        current_user.password_hash = hash_password(validated_password)

    if user_data.consent is not None:
        current_user.consent = user_data.consent

    if user_data.premium is not None:
        current_user.premium = user_data.premium

    updated_user = user_repository.update(db, current_user)
    return get_current_user_profile(updated_user)


def delete_user(
    db: Session,
    current_user,
):
    user_repository.delete(db, current_user)
    return {"detail": "User account and related data deleted."}


def delete_user_data(
    db: Session,
    current_user,
):
    # TODO: implementar borrado de lecturas, insights cacheados y reportes
    # sin borrar a current_user
    raise NotImplementedError("delete_user_data repository logic not implemented yet")