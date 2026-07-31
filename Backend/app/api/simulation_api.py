from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.user import User
from app.schemas.simulation_schema import (
    SimulationCreate,
    SimulationResponse,
)
from app.security.auth import get_current_user
from app.services.simulation_service import create_simulation

router = APIRouter(
    prefix="/simulations",
    tags=["Simulations"]
)


@router.post("/", response_model=SimulationResponse)
def create_new_simulation(
    simulation: SimulationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return create_simulation(
        db,
        simulation,
        current_user.user_id
    )