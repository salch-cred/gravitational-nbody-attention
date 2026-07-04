from fastapi import FastAPI
from pydantic import BaseModel
from src.model import NBodyAttention
app = FastAPI()
attention = NBodyAttention()
class MassData(BaseModel):
    mass1: float
    mass2: float
    dist: float
@app.post("/force")
def force(data: MassData):
    return {"gravitational_force": attention.compute_force(data.mass1, data.mass2, data.dist)}