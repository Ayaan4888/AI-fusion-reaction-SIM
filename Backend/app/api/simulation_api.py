from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.database.database import get_db
from app.models.user import User
from app.schemas.simulation_schema import (
    SimulationCreate,
    SimulationResponse,
)
from app.security.auth import get_current_user
from app.services.simulation_service import (
    create_simulation,
    get_user_simulations
)
from app.services.simulation_service import (
    create_simulation,
    get_user_simulations,
    get_simulation_by_id
)
from app.services.simulation_service import (
    create_simulation,
    get_user_simulations,
    get_simulation_by_id,
    delete_simulation
)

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

@router.get("/", response_model=list[SimulationResponse])
def get_my_simulations(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_user_simulations(
        db,
        current_user.user_id
    )

#get simulation by id
@router.get("/{simulation_id}", response_model=SimulationResponse)
def get_simulation(
    simulation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    simulation = get_simulation_by_id(
        db,
        simulation_id,
        current_user.user_id
    )

    if simulation is None:
        raise HTTPException(
            status_code=404,
            detail="Simulation not found."
        )

    return simulation

#delete simulation
@router.delete("/{simulation_id}")
def delete_user_simulation(
    simulation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    deleted = delete_simulation(
        db,
        simulation_id,
        current_user.user_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Simulation not found."
        )

    return {
        "message": "Simulation deleted successfully."
    }