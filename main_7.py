
from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/users", tags=["Работа с докер контейнерами"])
async def get_users():
    return [{"id": 1, "name": "werter"}]

if __name__ == "__main__":
    uvicorn.run("main_7:app", host="0.0.0.0", port=8000, reload=True)



