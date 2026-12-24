from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.auth import SignupRequest, LoginRequest
from app.schemas.user import UserResponse
from app.controllers.auth_controller import signup, login, me
from app.core.dependencies import get_current_user


router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/signup", response_model=UserResponse, status_code=201)
def signup_route(data: SignupRequest, db: Session = Depends(get_db)):
    return signup(data, db)


@router.post("/login")
def login_route(data: LoginRequest, db: Session = Depends(get_db)):
    return login(data, db)


@router.get("/me", response_model=UserResponse)
def me_route(current_user=Depends(get_current_user)):
    return me(current_user)