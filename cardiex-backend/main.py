from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import models, database
from routers import auth_router, health_router, symptom_router, ai_router, medication_router, metric_router, family_router, analytics_router, report_router, alert_router
from ai.embedding_service import init_knowledge_base

# Create database tables (For Phase 1 simplicity)
models.Base.metadata.create_all(bind=database.engine)

# Initialize Vector DB
init_knowledge_base()

app = FastAPI(
    title="Cardiex Backend API",
    description="AI-powered Cardiac Risk & Emergency Intelligence App Backend",
    version="1.0.0"
)

# CORS Middleware
origins = [
    "http://localhost",
    "http://localhost:3000",
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(auth_router.router)
app.include_router(health_router.router)
app.include_router(symptom_router.router)
app.include_router(ai_router.router)
app.include_router(medication_router.router)
app.include_router(metric_router.router)
app.include_router(family_router.router)
app.include_router(analytics_router.router)
app.include_router(report_router.router)
app.include_router(alert_router.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to Cardiex API. Visit /docs for Swagger UI."}
