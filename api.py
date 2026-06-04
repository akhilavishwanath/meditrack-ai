from fastapi import FastAPI
from data.database import fetch_reports, fetch_hospitals, fetch_medicines

app = FastAPI(title="Health API", version="1.0")


@app.get("/")
def home():  # noqa: F401
    return {"message": "Health API is running"}


home  # noqa: F401


@app.get("/reports")
def get_reports():  # noqa: F401
    return fetch_reports()


get_reports  # noqa: F401


@app.get("/hospitals")
def get_hospitals():  # noqa: F401
    return fetch_hospitals()


get_hospitals  # noqa: F401


@app.get("/medicines")
def get_medicines():  # noqa: F401
    return fetch_medicines()


get_medicines  # noqa: F401
