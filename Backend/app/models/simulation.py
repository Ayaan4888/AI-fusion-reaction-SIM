from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database.database import Base


class Simulation(Base):
    __tablename__ = "simulations"

    simulation_id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.user_id"),
        nullable=False
    )

    simulation_name = Column(String(100), nullable=False)

    plasma_temperature = Column(Float, nullable=False)

    plasma_density = Column(Float, nullable=False)

    magnetic_field_strength = Column(Float, nullable=False)

    reactor_pressure = Column(Float, nullable=False)

    fuel_injection_rate = Column(Float, nullable=False)

    simulation_time = Column(Float, nullable=False)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    user = relationship(
    "User",
    back_populates="simulations"
)