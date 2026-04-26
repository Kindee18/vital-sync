from fastapi import FastAPI
import os
import time

app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "Telehealth Service Online", "version": "1.0.0"}

@app.get("/session/{session_id}")
def get_session(session_id: str):
    # Simulate some work
    time.sleep(0.1)
    return {"session_id": session_id, "status": "active", "timestamp": time.time()}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
