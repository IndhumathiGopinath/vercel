from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict
import numpy as np

app = FastAPI()

# Enable CORS for any origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["POST"],
    allow_headers=["*"],
)

class TelemetryRequest(BaseModel):
    regions: List[str]
    threshold_ms: float

# Dummy telemetry data (replace with actual data or read from a file if you have)
telemetry_data = {
    "amer": [{"latency": 100, "uptime": 99}, {"latency": 200, "uptime": 98}],
    "apac": [{"latency": 150, "uptime": 97}, {"latency": 190, "uptime": 96}],
    # Add other regions as needed
}

@app.post("/")
def calculate_metrics(request: TelemetryRequest):
    result = {}
    for region in request.regions:
        data = telemetry_data.get(region, [])
        latencies = [d["latency"] for d in data]
        uptimes = [d["uptime"] for d in data]
        breaches = sum(1 for l in latencies if l > request.threshold_ms)
        
        if latencies:
            avg_latency = float(np.mean(latencies))
            p95_latency = float(np.percentile(latencies, 95))
            avg_uptime = float(np.mean(uptimes))
        else:
            avg_latency = p95_latency = avg_uptime = 0.0
        
        result[region] = {
            "avg_latency": avg_latency,
            "p95_latency": p95_latency,
            "avg_uptime": avg_uptime,
            "breaches": breaches
        }
    return result
