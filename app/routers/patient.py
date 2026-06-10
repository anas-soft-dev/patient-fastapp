from fastapi import APIRouter
from app.models.patient import Patient
import json
from app.services.filehandeling import read, write

patient_router = APIRouter(prefix="/api/patient",tags=["Patient"])

@patient_router.post("")
def save(patient: Patient):
    patients = read()
    patients.append(patient.model_dump())
    write(patients)
    return patient

@patient_router.get("")
def view():
    data = read()
    return data