from fastapi import Body, FastAPI, Response
from fastapi.responses import JSONResponse

app = FastAPI(
    title="Task API",
    version="1.0",
    description="A small in-memory CRUD API for managing to-do tasks.",
)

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


def bad_request(message: str):
    """Return the assignment's required 400 error shape."""
    return JSONResponse(status_code=400, content={"error": message})


def next_task_id() -> int:
    """Choose the next free id from the in-memory task list."""
    return max((task["id"] for task in tasks), default=0) + 1


def validate_update_body(body: dict[str, object] | None):
    """Validate the title/done fields allowed in a task update."""
    if not isinstance(body, dict) or not body:
        return None, bad_request("body must include title and/or done")

    updates: dict[str, object] = {}
    if "title" in body:
        title = body["title"]
        if not isinstance(title, str) or not title.strip():
            return None, bad_request("title cannot be empty")
        updates["title"] = title.strip()

    if "done" in body:
        done = body["done"]
        if not isinstance(done, bool):
            return None, bad_request("done must be true or false")
        updates["done"] = done

    if not updates:
        return None, bad_request("body must include title and/or done")

    return updates, None


@app.get(
    "/",
    summary="Describe the API",
    description="Show the API name, version, and main task endpoint.",
    tags=["Meta"],
)
def read_root():
    """Return the API name, version, and main endpoint list."""
    return {"name": "Task API", "version": "1.0", "endpoints": ["/tasks"]}


@app.get(
    "/health",
    summary="Check service health",
    description="Confirm that the server is running and ready for requests.",
    tags=["Meta"],
)
def read_health():
    """Return a small health-check response for uptime checks."""
    return {"status": "ok"}


@app.get(
    "/tasks",
    summary="List all tasks",
    description="Return every task currently stored in the in-memory list.",
    tags=["Tasks"],
)
def list_tasks():
    """Return every task currently stored in memory."""
    return tasks


@app.get(
    "/tasks/{task_id}",
    summary="Get one task",
    description="Return one task by id, or a 404 JSON error if it is missing.",
    tags=["Tasks"],
)
def read_task(task_id: int):
    """Return one task by id, or a 404 JSON error when it does not exist."""
    task = find_task(task_id)
    if task is None:
        return task_not_found(task_id)

    return task


@app.post(
    "/tasks",
    status_code=201,
    summary="Create a task",
    description="Create a task from a non-empty title and set done to false.",
    tags=["Tasks"],
)
def create_task(body: dict[str, object] | None = Body(default=None)):
    """Create a task from a non-empty title and return it with status 201."""
    title = body.get("title") if isinstance(body, dict) else None
    if not isinstance(title, str) or not title.strip():
        return bad_request("title is required and cannot be empty")

    new_task = {"id": next_task_id(), "title": title.strip(), "done": False}
    tasks.append(new_task)
    return new_task


@app.put(
    "/tasks/{task_id}",
    summary="Update a task",
    description="Update a task title and/or done value, or return 400/404 errors.",
    tags=["Tasks"],
)
def update_task(task_id: int, body: dict[str, object] | None = Body(default=None)):
    """Update a task title and/or done state, returning the updated task."""
    task = find_task(task_id)
    if task is None:
        return task_not_found(task_id)

    updates, error = validate_update_body(body)
    if error is not None:
        return error

    task.update(updates)
    return task


@app.delete(
    "/tasks/{task_id}",
    summary="Delete a task",
    description="Remove one task by id and return status 204 with no body.",
    tags=["Tasks"],
)
def delete_task(task_id: int):
    """Delete a task by id and return status 204 with an empty body."""
    task = find_task(task_id)
    if task is None:
        return task_not_found(task_id)

    tasks.remove(task)
    return Response(status_code=204)
