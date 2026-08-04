from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(title="Task API", version="1.0")

tasks = [
    {"id": 1, "title": "Learn HTTP basics", "done": True},
    {"id": 2, "title": "Build a CRUD API", "done": False},
    {"id": 3, "title": "Test endpoints in Swagger UI", "done": False},
]


def find_task(task_id: int):
    """Find one task in the in-memory list by id."""
    return next((task for task in tasks if task["id"] == task_id), None)


def task_not_found(task_id: int):
    """Return the assignment's required 404 error shape."""
    return JSONResponse(
        status_code=404,
        content={"error": f"Task {task_id} not found"},
    )


@app.get("/", summary="Describe the API")
def read_root():
    """Return the API name, version, and main endpoint list."""
    return {"name": "Task API", "version": "1.0", "endpoints": ["/tasks"]}


@app.get("/health", summary="Check service health")
def read_health():
    """Return a small health-check response for uptime checks."""
    return {"status": "ok"}


@app.get("/tasks", summary="List all tasks")
def list_tasks():
    """Return every task currently stored in memory."""
    return tasks


@app.get("/tasks/{task_id}", summary="Get one task")
def read_task(task_id: int):
    """Return one task by id, or a 404 JSON error when it does not exist."""
    task = find_task(task_id)
    if task is None:
        return task_not_found(task_id)

    return task
