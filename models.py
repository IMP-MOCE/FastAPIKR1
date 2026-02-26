from pydantic import BaseModel, Field, field_validator
import re

# 1.4
class User(BaseModel):
    name: str
    id: int

# 1.5
class UserAge(BaseModel):
    name: str
    age: int

# 2.1 и 2.2
class Feedback(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    message: str = Field(min_length=10, max_length=500)

    @field_validator('message')
    @classmethod
    def check_forbidden_words(cls, v: str) -> str:
        forbidden_pattern = re.compile(r'(кринж|рофл|вайб)', re.IGNORECASE)
        if forbidden_pattern.search(v):
            raise ValueError('Использование недопустимых слов')
        return v