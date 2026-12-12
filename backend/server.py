from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="JobTrack API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "JobTrack API is running"}

applications = []

@app.get("/api/applications")
def get_applications():
    return applications

@app.post("/api/applications")
def add_application(application: dict):
    applications.append(application)
    return application
