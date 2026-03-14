from fastapi import APIRouter, Depends, HTTPException
from app.api.deps import get_current_user
from app.db.mongodb import get_db

router = APIRouter()

@router.get("/patients")
async def list_patients(current_user=Depends(get_current_user), db=Depends(get_db)):
    if current_user["role"] != "provider":
        raise HTTPException(status_code=403, detail="Providers only")
    
    patients = await db.users.find({"role": "patient"}, {"password": 0}).to_list(length=100)
    for p in patients:
        p["_id"] = str(p["_id"])
        
        # Calculate Compliance (Mock Logic for MVP)
        # In real app, query goals collection
        p["compliance_status"] = "Compliant" if len(p.get("allergies", "")) > 0 else "Action Required"
        
    return patients

@router.get("/patients/{patient_id}")
async def get_patient_detail(patient_id: str, current_user=Depends(get_current_user), db=Depends(get_db)):
    if current_user["role"] != "provider":
        raise HTTPException(status_code=403, detail="Providers only")
    
    patient = await db.users.find_one({"_id": patient_id})
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    
    patient.pop("password", None)
    patient["_id"] = str(patient["_id"])
    return patient