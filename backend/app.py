from fastapi import FastAPI
from sqlalchemy.orm import Session

from database import engine
from database import SessionLocal
from models import Base
from models import Incident
from schemas import IncidentCreate

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="RAAHI Backend",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to RAAHI Backend",
        "status": "Running"
    }


@app.post("/incident")
def create_incident(incident: IncidentCreate):

    db: Session = SessionLocal()

    db_incident = Incident(
        vehicle_id=incident.vehicle_id,
        latitude=incident.latitude,
        longitude=incident.longitude,
        speed=incident.speed,
        status=incident.status
    )

    db.add(db_incident)
    db.commit()
    db.refresh(db_incident)

    db.close()

    return {
        "message": "Incident Stored Successfully",
        "id": db_incident.id
    }
@app.get("/incidents")
def get_incidents():

    db = SessionLocal()

    incidents = db.query(Incident).all()

    db.close()

    return incidents