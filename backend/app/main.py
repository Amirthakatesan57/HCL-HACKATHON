from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.api.routes import auth_routes, patient_routes, provider_routes, profile_routes
from app.core.config import settings

app = FastAPI(title="HealthGuard API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Restrict in production to specific domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global Exception Handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal Server Error", "message": str(exc)},
    )

app.include_router(auth_routes.router, prefix="/api/v1/auth", tags=["Auth"])
app.include_router(patient_routes.router, prefix="/api/v1/patient", tags=["Patient"])
app.include_router(provider_routes.router, prefix="/api/v1/provider", tags=["Provider"])
app.include_router(profile_routes.router, prefix="/api/v1/profile", tags=["Profile"])

@app.get("/")
def read_root():
    return {"status": "HealthGuard API Running", "version": "2.0-MVP"}