from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import auth_routes, patient_routes, provider_routes, profile_routes

app = FastAPI(title="HealthGuard API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_routes.router, prefix="/api/v1/auth", tags=["Auth"])
app.include_router(patient_routes.router, prefix="/api/v1/patient", tags=["Patient"])
app.include_router(provider_routes.router, prefix="/api/v1/provider", tags=["Provider"])
app.include_router(profile_routes.router, prefix="/api/v1/profile", tags=["Profile"])

@app.get("/")
def read_root():
    return {"status": "HealthGuard API Running", "milestone": "2"}