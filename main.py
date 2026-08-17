"""
FastAPI Server & Web Entrypoint for Vercel / Cloud Deployment.
Serves static files, API readiness data, and case study.
"""

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
import json
import os

app = FastAPI(
    title="100-App AI Product Ops Research API",
    description="API for inspecting 100-app AI readiness research dataset and verification results."
)

# Root endpoint: Serve the standalone Case Study
@app.get("/")
async def serve_root():
    if os.path.exists("output/case-study.html"):
        return FileResponse("output/case-study.html")
    elif os.path.exists("index.html"):
        return FileResponse("index.html")
    return {"status": "ok", "message": "100-App AI Product Ops System"}

# Case study direct route
@app.get("/case-study")
async def serve_case_study():
    return FileResponse("output/case-study.html")

# API: Get all 100 apps
@app.get("/api/apps")
async def get_apps():
    with open("data/apps.json", "r", encoding="utf-8") as f:
        return JSONResponse(content=json.load(f))

# API: Get final verified dataset
@app.get("/api/results")
async def get_results():
    with open("data/final_results.json", "r", encoding="utf-8") as f:
        return JSONResponse(content=json.load(f))

# API: Get verification metrics
@app.get("/api/verification")
async def get_verification():
    with open("data/verification_results.json", "r", encoding="utf-8") as f:
        return JSONResponse(content=json.load(f))

# Mount static directories if they exist
if os.path.exists("output"):
    app.mount("/output", StaticFiles(directory="output"), name="output")
if os.path.exists("web"):
    app.mount("/web", StaticFiles(directory="web"), name="web")
if os.path.exists("screenshots"):
    app.mount("/screenshots", StaticFiles(directory="screenshots"), name="screenshots")
if os.path.exists("data"):
    app.mount("/data", StaticFiles(directory="data"), name="data")
