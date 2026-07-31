from pydantic import BaseModel


class SimulationCreate(BaseModel):
    simulation_name: str
    plasma_temperature: float
    plasma_density: float
    magnetic_field_strength: float
    reactor_pressure: float
    fuel_injection_rate: float
    simulation_time: float


class SimulationResponse(SimulationCreate):
    simulation_id: int
    user_id: int

    class Config:
        from_attributes = True