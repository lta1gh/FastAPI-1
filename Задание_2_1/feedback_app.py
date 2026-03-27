from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Feedback(BaseModel):
    name: str
    message: str

feedbacks: List[Feedback] = []

@app.post("/feedback")
async def create_feedback(feedback: Feedback):
    feedbacks.append(feedback)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}