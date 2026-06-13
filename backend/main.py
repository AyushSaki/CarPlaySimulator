from fastapi import FastAPI
import random
import time

app = FastAPI()

vehicle = {
    "speed": 0,
    "fuel": 100.0,
    "battery": 100.0,
    "temperature": 70.0,
    "distance": 0.0
}

last_update = time.time()

@app.get("/")
def home():
    return {"system": "CarPlay Simulator"}

@app.get("/vehicle")
def vehicle_status():
    global last_update

    now = time.time()
    delta = now - last_update
    last_update = now

    # Accelerate or brake
    vehicle["speed"] += random.randint(-8, 12)
    vehicle["speed"] = max(0, min(140, vehicle["speed"]))

    # Distance traveled
    vehicle["distance"] += (vehicle["speed"] * delta) / 3600

    # Fuel consumption
    vehicle["fuel"] -= vehicle["speed"] * 0.0008
    vehicle["fuel"] = max(0, vehicle["fuel"])

    # Battery drain
    vehicle["battery"] -= 0.002
    vehicle["battery"] = max(0, vehicle["battery"])

    # Temperature reacts to speed
    vehicle["temperature"] = min(
        110,
        70 + (vehicle["speed"] * 0.25)
    )

    return {
        "speed": int(vehicle["speed"]),
        "fuel": int(vehicle["fuel"]),
        "battery": int(vehicle["battery"]),
        "temperature": int(vehicle["temperature"]),
        "distance": round(vehicle["distance"], 2)
    }
