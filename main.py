from fastapi import FastAPI, BackgroundTasks, HTTPException
from pydantic import BaseModel
import asyncio
import time

app = FastAPI(title="Digital Twin Engine")


# --- Data Models ---
class SensorData(BaseModel):
    sensor_id: str
    sensor_type: str  # "TEMPERATURE" or "CURRENT"
    value: float


# --- Digital Twin Logic ---
class TwinLogic:
    @staticmethod
    def validate_physics(data: SensorData):
        # Physics Rule: Current cannot be negative, Temp cannot exceed melting point
        if data.sensor_type == "TEMPERATURE" and data.value > 1500:
            return False
        return data.value >= 0

    @staticmethod
    async def run_ai_prediction(data: SensorData):
        # Simulating AI Inference
        await asyncio.sleep(0.05)
        thresholds = {"TEMPERATURE": 75.0, "CURRENT": 50.0}
        return data.value > thresholds.get(data.sensor_type, 100)

    @staticmethod
    async def breaker_system():
        print("⏳ BREAKER LOGIC: Analyzing spike stability...")
        await asyncio.sleep(2)  # Delay logic
        print("🚨 ACTION: Breaker Tripped via Backend!")


# --- API Endpoints ---
@app.post("/ingest")
async def ingest_data(data: SensorData, background_tasks: BackgroundTasks):
    # 1. Update State (Logging)
    print(f"📥 Data Ingested: {data.sensor_id} -> {data.value}")

    # 2. Validate Physics
    if not TwinLogic.validate_physics(data):
        raise HTTPException(status_code=400, detail="Physics Validation Failed: Invalid Reading")

    # 3. Run AI Prediction
    threat_detected = await TwinLogic.run_ai_prediction(data)

    if threat_detected:
        if data.sensor_type == "CURRENT":
            # BackgroundTask ensures the API responds immediately
            # while the breaker logic waits in the background.
            background_tasks.add_task(TwinLogic.breaker_system)
            return {"status": "CRITICAL", "action": "Breaker Delay Initiated"}

        return {"status": "WARNING", "action": "Alert Logged"}

    return {"status": "STABLE", "action": "None"}


@app.get("/health")
async def health_check():
    return {"status": "Twin Engine Online"}