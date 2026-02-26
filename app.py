import os
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from models import User, UserAge, Feedback

app = FastAPI()

feedbacks = []

# 1.1
@app.get("/")
def read_root():
    return {"message": "Авторелоад действительно работает"}

# 1.2
@app.get("/html")
def read_html():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, "index.html")
    
    return FileResponse(file_path)

# 1.3
class CalculateInput(BaseModel):
    num1: float
    num2: float

@app.post("/calculate")
def calculate(data: CalculateInput):
    return {"result": data.num1 + data.num2}

# 1.4
user_instance = User(name="Ваше Имя и Фамилия", id=1)

@app.get("/users")
def get_users():
    return user_instance

# 1.5
@app.post("/user")
def create_user(user: UserAge):
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }

# 2.1 и 2.2
@app.post("/feedback")
def submit_feedback(feedback: Feedback):
    feedbacks.append(feedback.model_dump())
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}