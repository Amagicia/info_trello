from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)

from app.repositories.user_repository import UserRepository


class AuthService:

    def __init__(self, repository: UserRepository):
        self.repository = repository

    def signup(self, data):
        email = str(data.email).lower()

        existing_user = self.repository.get_by_email(email)

        if existing_user:
            raise ValueError("Email already registered")

        hashed_password = hash_password(data.password)

        user = self.repository.create(
            name=data.name,
            email=email,
            password_hash=hashed_password
        )

        return user

    def login(self, data):
        email = str(data.email).lower()

        user = self.repository.get_by_email(email)

        if not user or not verify_password(
            data.password,
            user.password_hash
        ):
            raise ValueError("Invalid email or password")

        token = create_access_token(user.id)

        return {
            "access_token": token,
            "token_type": "bearer"
        }