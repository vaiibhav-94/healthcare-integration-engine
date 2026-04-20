from fastapi import FastAPI
from pydantic import BaseModel
from parser.hl7_parser import parse_hl7_message
from models.db import SessionLocal, LabResult

app = FastAPI(title="Healthcare Integration Engine")

# Request model
class HL7Message(BaseModel):
    message: str

# Home route
@app.get("/")
def home():
    return {"message": "Healthcare Integration Engine Running"}

# Parse + Save API
@app.post("/parse-and-save/")
def parse_and_save(data: HL7Message):
    parsed = parse_hl7_message(data.message)

    db = SessionLocal()

    record = LabResult(
        patient_id=parsed.get("patient_id"),
        patient_name=parsed.get("patient_name"),
        test_name=parsed.get("test_name"),
        result=parsed.get("result")
    )

    db.add(record)
    db.commit()
    db.close()

    return {
        "status": "saved",
        "data": parsed
    }

# Fetch patient data
@app.get("/patients/{patient_id}")
def get_patient(patient_id: str):
    db = SessionLocal()

    records = db.query(LabResult).filter(LabResult.patient_id == patient_id).all()

    db.close()

    return [
        {
            "patient_id": r.patient_id,
            "patient_name": r.patient_name,
            "test_name": r.test_name,
            "result": r.result
        }
        for r in records
    ]