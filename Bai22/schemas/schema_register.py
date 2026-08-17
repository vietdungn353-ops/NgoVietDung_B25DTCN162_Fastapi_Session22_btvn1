from pydantic import BaseModel, ConfigDict


class RegisterCreater(BaseModel):
    username: str
    password: str


class RegisterResponse(BaseModel):
    id: int
    username: str
    hasded_password: str

    model_config = ConfigDict(from_attributes=True)
