""" работа с pydantic"""
from fastapi import FastAPI
from pydantic import BaseModel,Field,EmailStr,ConfigDict

app=FastAPI()


data={"email":"wer@rambler.ru",
      "age":12,
      "counter":None,
      }
data_1 = {
    "email": "test@mail.ru",  # ✅ Добавили email
    "age": 25,                # ✅ Добавили age
    "counter": "abc123",      # ✅ Добавили counter
    "pin": 12345
}


class UserSchema(BaseModel):
    email:EmailStr
    age:int=Field(ge=0,le=130)
    counter:str| None=Field(max_length=10)

    model_config=ConfigDict(extra="forbid") # запрешает добавлять поля

class UserExtensioon(UserSchema):
    pin: int

users=[]

@app.post("/users",summary="Добавленик юзеров",tags=["Работа с пользователями"])
def add_user(user: UserSchema):
    users.append(user)
    return {"message": "user"}

@app.get("/users",tags=["Получение пролбьователей"])
def get_users()->list[UserSchema]:
    return users




print(repr(UserSchema(**data)))
print(repr(UserExtensioon(**data_1)))

