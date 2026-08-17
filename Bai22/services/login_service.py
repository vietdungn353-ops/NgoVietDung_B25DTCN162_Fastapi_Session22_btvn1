from schemas import LoginCreate, LoginResponse
from sqlalchemy.orm import Session
from models import Register
from utils import verify_password, create_access_token


def login_user(user: LoginCreate, db: Session):
    existing_user = db.query(Register).filter(
        Register.username == user.username).first()
    if existing_user is None:
        return None

    if not verify_password(
        password=user.password,
        hasd_password=existing_user.hasded_password
    ):
        return None

    access_token = create_access_token(existing_user.id)

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
