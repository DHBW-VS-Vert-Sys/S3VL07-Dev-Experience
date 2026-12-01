from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import Base, engine, get_db
import crud

Base.metadata.create_all(bind=engine)
app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/sensors")
def list_sensors(db: Session = Depends(get_db)):
    return crud.get_sensors(db)

@app.get("/sensors/{sensor_id}/measurements")
def get_measurements(sensor_id: int, db: Session = Depends(get_db)):
    return crud.get_measurements_by_sensor(db, sensor_id)

@app.post("/sensors")
def create_sensor(name: str, value: float, db: Session = Depends(get_db)):
    return crud.create_sensor(db, name, value)
