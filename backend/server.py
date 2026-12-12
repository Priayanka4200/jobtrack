from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from uuid import uuid4

app = FastAPI(title="JobTrack API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

applications = []


@app.get("/")
def home():
    return {"message": "JobTrack API is running"}


@app.get("/api/applications")
def get_applications():
    return applications


@app.post("/api/applications")
def add_application(application: dict):
    application["id"] = str(uuid4())
    applications.append(application)
    return application


@app.put("/api/applications/{application_id}")
def update_application(application_id: str, application: dict):

    for i, existing in enumerate(applications):

        if existing["id"] == application_id:

            applications[i] = {
                **existing,
                **application,
                "id": application_id
            }

            return applications[i]

    raise HTTPException(status_code=404, detail="Application not found")


@app.delete("/api/applications/{application_id}")
def delete_application(application_id: str):

    for i, application in enumerate(applications):

        if application["id"] == application_id:

            deleted = applications.pop(i)

            return {
                "message": "Application deleted",
                "application": deleted
            }

    raise HTTPException(status_code=404, detail="Application not found")
