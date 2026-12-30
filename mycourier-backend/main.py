from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from db import create_tables, start_route

app = FastAPI()

create_tables()

class Shift(BaseModel):
    driver_id: int


@app.post("/shifts/start")
async def add_start_shift(shift: Shift):
    result = start_route(shift.driver_id)

    if result["status"] == "error":
        raise HTTPException(status_code=409, detail=result["message"])

    return result

@app.post("/shifts/pause")
async def pause_shift(shift: Shift):
    return {'driver_id': shift.driver_id, 'type': 'pause'}
    # pausing the shift

@app.post("/shifts/resume")
async def resume_shift(shift: Shift):
    return {'driver_id': shift.driver_id, 'type': 'resume'}
    # resuming the shift

@app.post("/shifts/stop")
async def stop_shift(shift: Shift):
    return {'driver_id': shift.driver_id, 'type': 'stop'}
    # stopping the shift