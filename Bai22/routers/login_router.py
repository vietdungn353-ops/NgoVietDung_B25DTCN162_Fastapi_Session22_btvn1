from fastapi import APIRouter, Depends, HTTPException, status
from schemas import LoginResponse, LoginCreate
from services import login_user
from sqlalchemy.orm import Session
from database import get_db

router = APIRouter(prefix="/api", tags=['Login'])
@router.post("/login", response_model=LoginResponse)
def login(user: LoginCreate, db: Session = Depends(get_db)):
    existing_user = login_user(user=user, db=db)
    if existing_user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='Tài khoản hoặc mật khẩu sai'
        )
    return existing_user

