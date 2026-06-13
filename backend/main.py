from fastapi import FastAPI
import random

app = FastAPI()

@app.get("/vehicle")
def vehicle():
    return {
        "speed": random.randint(0, 140),
        "fuel": random.randint(20, 100),
        "temperature": random.randint(70, 105),
        "battery": random.randint(50, 100)
    }
