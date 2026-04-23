from fastapi import FastAPI, Depends                 # FastAPI + dependency
from sqlalchemy.orm import Session                   # DB session
from app.database import SessionLocal, engine, Base  # DB connection
from app.models import doctor                        # Doctor model

app = FastAPI()                                      # FastAPI app create

Base.metadata.create_all(bind=engine)                # Table create


# 🔌 DB connection function
def get_db():
    db = SessionLocal()                              # DB open
    try:
        yield db                                     # return DB
    finally:
        db.close()                                   # close DB


# 🧑‍⚕️ CREATE DOCTOR API
@app.post("/doctors")
def create_doctor(
    name: str,
    specialization: str,
    email: str,
    db: Session = Depends(get_db)
):
    new_doctor = doctor.Doctor(                      # create object
        name=name,
        specialization=specialization,
        email=email
    )
    db.add(new_doctor)                               # add to DB
    db.commit()                                      # save
    db.refresh(new_doctor)                           # refresh
    return new_doctor                                # return response