import bcrypt


def hasd_password(password: str) -> str:
    salt = bcrypt.gensalt()
    hasded_password = bcrypt.hashpw(
        password.encode("utf-8"),
        salt
    )
    return hasded_password.decode("utf-8")


def verify_password(password: str, hasd_password: str) -> bool:
    return bcrypt.checkpw(password.encode("utf-8"), hasd_password.encode("utf-8"))
