from fastapi import FastAPI
from models import User

app = FastAPI()

user = User(name="Епифанов Игорь", id=1)

@app.get("/users")
async def get_user():
    return user