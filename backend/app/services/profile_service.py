from fastapi import APIRouter, Depends, HTTPException
from app.api.deps import get_current_user
from app.db.mongodb import get_db
from app.services.audit_service import log_audit_action
from pydantic import BaseModel

router = APIRouter()

class ProfileUpdate(BaseModel):
    full_name: str = None
    allergies: str = None
    medications: str = None
    phone: str = None

@router.get("/me")
async def get_profile(current_user=Depends(get_current_user), db=Depends(get_db)):
    user = await db.users.find_one({"email": current_user["email"]})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    await log_audit_action(db, current_user["email"], "VIEW_PROFILE", "user_profile")
    
    # Remove password from response
    user.pop("password", None)
    user["_id"] = str(user["_id"])
    return user

@router.put("/me")
async def update_profile(profile: ProfileUpdate, current_user=Depends(get_current_user), db=Depends(get_db)):
    update_data = {k: v for k, v in profile.dict().items() if v is not None}
    if not update_data:
        raise HTTPException(status_code=400, detail="No data to update")
    
    await db.users.update_one({"email": current_user["email"]}, {"$set": update_data})
    await log_audit_action(db, current_user["email"], "UPDATE_PROFILE", "user_profile", str(update_data))
    
    return {"message": "Profile updated successfully"}