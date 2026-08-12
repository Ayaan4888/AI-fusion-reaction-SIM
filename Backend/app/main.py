from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database.database import engine, Base

# Import models
from app.models.user import User
from app.models.simulation import Simulation
# Import API routers
from app.api.user_api import router as user_router
from app.api.simulation_api import router as simulation_router
# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Driven Nuclear Fusion Optimization and Simulation",
    version="1.0.0"
)
#CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(user_router)
app.include_router(simulation_router)

@app.get("/")
def root():
    return {
        "message": "Backend is running successfully!"
    }