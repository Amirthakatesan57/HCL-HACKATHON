from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class GoalCreate(BaseModel):
    title: str
    target_value: int
    current_value: int = 0
    unit: str  # e.g., 'steps', 'minutes'

class GoalResponse(GoalCreate):
    id: str
    user_id: str
    created_at: datetime