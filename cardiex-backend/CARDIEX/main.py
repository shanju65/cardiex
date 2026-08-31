from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import traceback
import models, database
from routers import (
    auth_router, health_router, risk_router, dashboard_router, 
    daily_use_router, emergency_router, intelligence_router, ai_router, metrics_router,
    medications_router, reports_router, family_router
)

# Create database tables (For Phase 1 simplicity)
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(
    title="Cardiex Backend API",
    description="AI-powered Cardiac Risk & Emergency Intelligence App Backend",
    version="1.0.0"
)

# CORS Middleware
origins = [
    "http://localhost",
    "http://localhost:3000", # React default
    "http://localhost:5173", # Vite default
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    with open("error_log.txt", "a") as f:
        f.write(f"ERROR ON {request.url.path}:\n")
        f.write(traceback.format_exc())
        f.write("\n" + "="*50 + "\n")
    return JSONResponse(status_code=500, content={"message": "Internal Server Error", "error": str(exc)})


# Include Routers
app.include_router(auth_router.router)
app.include_router(health_router.router)
app.include_router(risk_router.router)
app.include_router(dashboard_router.router)
app.include_router(daily_use_router.router)
app.include_router(emergency_router.router)
app.include_router(intelligence_router.router)
app.include_router(ai_router.router)
app.include_router(metrics_router.router)
app.include_router(medications_router.router)
app.include_router(reports_router.router)
app.include_router(family_router.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to Cardiex API. Visit /docs for Swagger UI."}
