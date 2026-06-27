""" Авторизация """
from fastapi import FastAPI, HTTPException, Response,Depends
from authx import AuthX, AuthXConfig
from pydantic import BaseModel
import uvicorn

app = FastAPI(
    title="Auth API",
    description="API для авторизации",
    version="1.0.0"
)

config = AuthXConfig()
config.JWT_SECRET_KEY = "123456789"
config.JWT_ACCESS_COOKIE_NAME = "my_token"
config.JWT_TOKEN_LOCATION = ["cookies"]

security = AuthX(config=config)

class UserLoginSchema(BaseModel):
    username: str
    password: str

@app.post("/login", tags=["Авторизация"], summary="Вход пользователя")
async def login(response: Response, creads: UserLoginSchema):
    if creads.username == "test" and creads.password == "test":
        token = security.create_access_token(uid="123456")
        
        # Устанавливаем cookie
        response.set_cookie(
            key="my_token",  # Имя cookie
            value=token,
            httponly=True,
            max_age=3600,  # 1 час
            path="/"
        )
        
        return {"access_token": token, "message": "Успешный вход"}
    
    raise HTTPException(status_code=401, detail="Неправильный логин либо пароль")

@app.get("/protected",dependencies=[Depends(security.access_token_required)])
async def protected():
    # Простой защищенный маршрут
    return {"message": "Вы авторизованы!"}

@app.get("/")
def root():
    return {"message": "Auth API работает!"}

if __name__ == "__main__":
    uvicorn.run("main-4:app", reload=True, port=8000)