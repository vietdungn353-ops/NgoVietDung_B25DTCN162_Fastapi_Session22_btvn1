from schemas import RegisterCreater
from sqlalchemy.orm import Session
from models import Register
from utils import hasd_password


def register_user(user: RegisterCreater, db: Session):
    check_user = db.query(Register).filter(
        Register.username == user.username).first()

    if check_user:
        return None

    hasded_password = hasd_password(user.password)

    new_user = Register(
        username=user.username,
        hasded_password=hasded_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


