from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models import Sensor, Measurement
import random
import datetime

Base.metadata.create_all(bind=engine)
db: Session = SessionLocal()

db.query(Measurement).delete()
db.query(Sensor).delete()

# Define sensors
sensor_names = [
    "Temp Living Room",
    "Temp Bedroom",
    "Temp Office",
    "Humidity Basement",
    "CO2 Living Room",
    "CO2 Office",
    "Pressure Outdoor",
]

sensors = []
for name in sensor_names:
    s = Sensor(name=name)
    db.add(s)
    sensors.append(s)

db.commit()

# Generate multiple measurements for each sensor
for sensor in sensors:
    for i in range(20):  # 20 measurement rows per sensor
        value = random.uniform(18, 25) if "Temp" in sensor.name else \
                random.uniform(40, 80) if "Humidity" in sensor.name else \
                random.uniform(400, 800) if "CO2" in sensor.name else \
                random.uniform(980, 1030)

        timestamp = datetime.datetime.utcnow() - datetime.timedelta(minutes=5 * i)

        m = Measurement(
            sensor_id=sensor.id,
            value=value,
            timestamp=timestamp
        )
        db.add(m)

db.commit()
db.close()

print("Database seeded with realistic multi-measurement sensor data.")
