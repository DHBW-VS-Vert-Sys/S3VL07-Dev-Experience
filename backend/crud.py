from sqlalchemy.orm import Session
from models import Sensor, Measurement

def get_sensors(db: Session):
    return db.query(Sensor).all()

def get_measurements_by_sensor(db: Session, sensor_id: int):
    return (
        db.query(Measurement)
        .filter(Measurement.sensor_id == sensor_id)
        .order_by(Measurement.timestamp.desc())
        .all()
    )

def create_sensor(db: Session, name: str, value: float):
    new_sensor = Sensor(name=name, value=value)
    db.add(new_sensor)
    db.commit()
    db.refresh(new_sensor)
    return new_sensor
