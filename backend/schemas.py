from pydantic import BaseModel


class IncidentCreate(BaseModel):
    vehicle_id: str
    latitude: float
    longitude: float
    speed: float
    status: str