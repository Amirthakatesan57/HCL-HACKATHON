from fastapi import APIRouter, HTTPException, Depends
from app.models.user_model import UserCreate, UserLogin, Token
from app.db.mongodb import get_db
from app.core.security import get_password_hash, verify_password, create_access_token, validate_password_strength
from datetime import timedelta
from app.core.config import settings
from datetime import datetime

router = APIRouter()

@router.post("/register", response_model=dict)
async def register(user: UserCreate, db=Depends(get_db)):
    if not validate_password_strength(user.password):
        raise HTTPException(status_code=400, detail="Password must be 8+ chars, include uppercase and number")
        
    existing = await db.users.find_one({"email": user.email})
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    user_dict = user.dict()
    user_dict["password"] = get_password_hash(user.password)
    user_dict["created_at"] = datetime.utcnow()
    # Default health data for MVP
    user_dict["allergies"] = ""
    user_dict["medications"] = ""
    
    await db.users.insert_one(user_dict)
    return {"message": "User created successfully"}

@router.post("/login", response_model=Token)
async def login(user: UserLogin, db=Depends(get_db)):
    db_user = await db.users.find_one({"email": user.email})
    if not db_user or not verify_password(user.password, db_user["password"]):
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    
    access_token = create_access_token(
        data={"sub": db_user["email"], "role": db_user["role"]},
        expires_delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    return {"access_token": access_token, "token_type": "bearer"}