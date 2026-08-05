from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float

from database import Base


class Incident(Base):

    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)

    vehicle_id = Column(String)

    latitude = Column(Float)

    longitude = Column(Float)

    speed = Column(Float)

    status = Column(String)