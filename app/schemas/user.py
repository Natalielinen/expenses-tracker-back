from pydantic import BaseModel, Field, model_validator
from datetime import date

from app.schemas.plan import PlanResponse

class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str
    password_repeat: str
    email: str    

class UserResponse(BaseModel):
    id: int
    username: str
    email: str  