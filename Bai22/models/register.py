from database import Base
from sqlalchemy import Integer, String, Column


class Register(Base):
    __tablename__ = "register"
    id = Column(Integer, primary_key=True)
    username = Column(String(255), nullable=False)
    hasded_password = Column(String(255), nullable=False)
