from fastapi import APIRouter, Depends, HTTPException, status
from schemas import RegisterResponse, RegisterCreater
from sqlalchemy.orm import Session
from database import get_db
from services import register_user

router = APIRouter(prefix="/api", tags=["register"])


@router.post("/register", response_model=RegisterResponse)
def register(user: RegisterCreater, db: Session = Depends(get_db)):
    new_user = register_user(user=user, db=db)
    if not new_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Tài khoản đã tồn tại"
        )
    return new_user
