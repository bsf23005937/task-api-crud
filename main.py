from fastapi import FastAPI

app = FastAPI(title="Task API", version="1.0")


@app.get("/", summary="Describe the API")
def read_root():
    """Return the API name, version, and main endpoint list."""
    return {"name": "Task API", "version": "1.0", "endpoints": ["/tasks"]}


@app.get("/health", summary="Check service health")
def read_health():
    """Return a small health-check response for uptime checks."""
    return {"status": "ok"}
