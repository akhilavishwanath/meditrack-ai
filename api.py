from fastapi import FastAPI
from typing import List, Dict, Any  # noqa: F401
from data.database import fetch_reports, fetch_hospitals, fetch_medicines

app = FastAPI(title="Health API", version="1.0")


@app.get("/")
def home():  # noqa: F401
    return {"message": "Health API is running"}

@app.get("/reports")
def get_reports():  # noqa: F401
    return fetch_reports()

@app.get("/hospitals")
def get_hospitals():  # noqa: F401
    return fetch_hospitals()

@app.get("/medicines")
def get_medicines():  # noqa: F401
    return fetch_medicines()