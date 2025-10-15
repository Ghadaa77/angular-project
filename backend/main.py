from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


app =FastAPI(title="devices")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
Devices =[
    {
      "id": 1,
      "name": "Urine Sensor A1",
      "status": "active"
    },
    {
      "id": 2,
      "name": "Urine Sensor B2",
      "status": "inactive"
    },
    {
      "id": 3,
      "name": "Flow Meter C3",
      "status": "active"
    },
    {
      "id": 4,
      "name": "Telemetry Node D4",
      "status": "maintenance"
    }
]

@app.get("/devices")
def list_devices():
    return Devices

@app.get("/health")
def health():
    return {"ok": True}
