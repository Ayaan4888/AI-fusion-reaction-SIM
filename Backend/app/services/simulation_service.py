from sqlalchemy.orm import Session

from app.models.simulation import Simulation
from app.schemas.simulation_schema import SimulationCreate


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