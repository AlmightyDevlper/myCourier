from fastapi import FastAPI
from pydantic import BaseModel
from db import create_tables, start_route

app = FastAPI()

create_tables()

class Shift(BaseModel):
    driver_id: int


@app.post("/shifts/start")
async def add_start_shift(shift: Shift):
    start_route(shift.driver_id)
    return {"driver_id": shift.driver_id, "type": "start"}