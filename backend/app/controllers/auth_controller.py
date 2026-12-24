from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.user_repository import UserRepository
from app.services.auth_service import AuthService


def signup(data, db: Session):
    service = AuthService(UserRepository(db))

    try:
        return service.signup(data)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )


def login(data, db: Session):
    service = AuthService(UserRepository(db))

    try:
        return service.login(data)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )


def me(current_user):
    return current_user