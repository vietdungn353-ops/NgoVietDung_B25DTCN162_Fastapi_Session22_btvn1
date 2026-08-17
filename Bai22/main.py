from fastapi import FastAPI
from database import Base, engine
from routers.register_router import router as register_router
from routers.login_router import router as login_router
from routers.profile_router import router as profile_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(register_router)
app.include_router(login_router)
app.include_router(profile_router)

@app.get("/")
def check_db():
    return "Đã kết nối thành công"
