from fastapi import APIRouter, Depends, HTTPException
from app.db.mongodb import get_db
from app.models.goal_model import GoalCreate, GoalResponse
from datetime import datetime

router = APIRouter()

# Mock Dependency for Auth (Simplified for MVP)
async def get_current_user(token: str = None): 
    # In production, decode JWT here
    return {"email": "patient@example.com", "role": "patient"}

@router.get("/dashboard", response_model=dict)
async def get_patient_dashboard(current_user=Depends(get_current_user), db=Depends(get_db)):
    # Mock Data for MVP Speed
    return {
        "welcome": f"Welcome, {current_user['email']}",
        "goals": [
            {"title": "Steps", "current": 3620, "target": 6000, "unit": "steps"},
            {"title": "Sleep", "current": 6.5, "target": 8, "unit": "hours"}
        ],
        "reminders": [
            {"title": "Annual Blood Test", "date": "2025-01-21"}
        ],
        "health_tip": "Stay hydrated. Aim for 8 glasses of water."
    }

@router.post("/goals", response_model=GoalResponse)
async def create_goal(goal: GoalCreate, current_user=Depends(get_current_user), db=Depends(get_db)):
    goal_dict = goal.dict()
    goal_dict["user_id"] = "mock_user_id"
    goal_dict["created_at"] = datetime.utcnow()
    result = await db.goals.insert_one(goal_dict)
    goal_dict["id"] = str(result.inserted_id)
    return goal_dict