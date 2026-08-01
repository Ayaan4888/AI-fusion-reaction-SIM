from sqlalchemy.orm import Session

from app.models.simulation import Simulation
from app.schemas.simulation_schema import SimulationCreate

#create simulation 

def create_simulation(
    db: Session,
    simulation: SimulationCreate,
    user_id: int
):

    new_simulation = Simulation(
        user_id=user_id,
        simulation_name=simulation.simulation_name,
        plasma_temperature=simulation.plasma_temperature,
        plasma_density=simulation.plasma_density,
        magnetic_field_strength=simulation.magnetic_field_strength,
        reactor_pressure=simulation.reactor_pressure,
        fuel_injection_rate=simulation.fuel_injection_rate,
        simulation_time=simulation.simulation_time
    )

    db.add(new_simulation)
    db.commit()
    db.refresh(new_simulation)

    return new_simulation

from sqlalchemy.orm import Session

from app.models.simulation import Simulation

#get simulation by id
def get_user_simulations(
    db: Session,
    user_id: int
):
    return (
        db.query(Simulation)
        .filter(Simulation.user_id == user_id)
        .order_by(Simulation.created_at.desc())
        .all()
    )
def get_simulation_by_id(
    db: Session,
    simulation_id: int,
    user_id: int
):
    return (
        db.query(Simulation)
        .filter(
            Simulation.simulation_id == simulation_id,
            Simulation.user_id == user_id
        )
        .first()
    )

#delete simulation
def delete_simulation(
    db: Session,
    simulation_id: int,
    user_id: int
):
    simulation = (
        db.query(Simulation)
        .filter(
            Simulation.simulation_id == simulation_id,
            Simulation.user_id == user_id
        )
        .first()
    )

    if simulation is None:
        return False

    db.delete(simulation)
    db.commit()

    return True
