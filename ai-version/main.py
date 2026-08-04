from fastapi import Body, FastAPI, Response
from fastapi.responses import JSONResponse

app = FastAPI(
    title="AI Task API",
    version="1.0",
    description="AI-generated rematch version of the in-memory task CRUD API.",
)

STARTER_TASKS = [
    {"id": 1, "title": "Learn HTTP basics", "done": True},
    {"id": 2, "title": "Build a CRUD API", "done": False},
    {"id": 3, "title": "Test endpoints in Swagger UI", "done": False},
]

tasks = [task.copy() for task in STARTER_TASKS]


def json_error(status_code: int, message: str):
    """Return assignment-style error JSON instead of FastAPI's default detail key."""
    return JSONResponse(status_code=status_code, content={"error": message})


def get_task_index(task_id: int) -> int | None:
    """Return the list index for a task id, or None when it does not exist."""
    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            return index
    return None


def next_id() -> int:
    """Return the next available task id."""
    return max((task["id"] for task in tasks), default=0) + 1


def clean_title(value: object) -> str | None:
    """Accept only non-empty string titles."""
    if not isinstance(value, str):
        return None
    title = value.strip()
    return title or None


@app.get("/", tags=["Meta"], summary="Describe the API")
def root():
    """Return a small description of the API."""
    return {"name": "Task API", "version": "1.0", "endpoints": ["/tasks"]}


@app.get("/health", tags=["Meta"], summary="Health check")
def health():
    """Return server health."""
    return {"status": "ok"}


@app.get("/tasks", tags=["Tasks"], summary="List tasks")
def list_tasks():
    """Return every task in memory."""
    return tasks


@app.get(
    "/tasks/{task_id}",
    tags=["Tasks"],
    summary="Read one task",
    responses={404: {"description": "Task not found"}},
)
def get_task(task_id: int):
    """Return a task by id."""
    index = get_task_index(task_id)
    if index is None:
        return json_error(404, f"Task {task_id} not found")
    return tasks[index]


@app.post(
    "/tasks",
    status_code=201,
    tags=["Tasks"],
    summary="Create a task",
    responses={400: {"description": "Invalid request body"}},
)
def create_task(body: dict[str, object] | None = Body(default=None)):
    """Create a task from a JSON body with a non-empty title."""
    title = clean_title(body.get("title") if isinstance(body, dict) else None)
    if title is None:
        return json_error(400, "title is required and cannot be empty")

    task = {"id": next_id(), "title": title, "done": False}
    tasks.append(task)
    return task


@app.put(
    "/tasks/{task_id}",
    tags=["Tasks"],
    summary="Update a task",
    responses={
        400: {"description": "Invalid request body"},
        404: {"description": "Task not found"},
    },
)
def update_task(task_id: int, body: dict[str, object] | None = Body(default=None)):
    """Update title and/or done for an existing task."""
    index = get_task_index(task_id)
    if index is None:
        return json_error(404, f"Task {task_id} not found")

    if not isinstance(body, dict) or not body:
        return json_error(400, "body must include title and/or done")

    updates: dict[str, object] = {}

    if "title" in body:
        title = clean_title(body["title"])
        if title is None:
            return json_error(400, "title cannot be empty")
        updates["title"] = title

    if "done" in body:
        if not isinstance(body["done"], bool):
            return json_error(400, "done must be true or false")
        updates["done"] = body["done"]

    if not updates:
        return json_error(400, "body must include title and/or done")

    tasks[index] = {**tasks[index], **updates}
    return tasks[index]


@app.delete(
    "/tasks/{task_id}",
    tags=["Tasks"],
    summary="Delete a task",
    responses={404: {"description": "Task not found"}},
)
def delete_task(task_id: int):
    """Delete a task and return an empty 204 response."""
    index = get_task_index(task_id)
    if index is None:
        return json_error(404, f"Task {task_id} not found")

    tasks.pop(index)
    return Response(status_code=204)
