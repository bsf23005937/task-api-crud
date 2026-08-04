# Task API

A small Python FastAPI CRUD API for managing an in-memory to-do list, built for the Week 2 "Build your first CRUD API" assignment.

## Run locally

Requires Python 3.10+.

```powershell
python -m pip install -r requirements.txt; python -m uvicorn main:app --reload
```

Then open:

- API root: http://localhost:8000/
- Swagger UI: http://localhost:8000/docs

## Endpoints

| Method | Path | Description | Success status |
| --- | --- | --- | --- |
| GET | `/` | API name, version, and main endpoint list | 200 |
| GET | `/health` | Health check | 200 |
| GET | `/tasks` | List all tasks | 200 |
| GET | `/tasks/{id}` | Get one task by id | 200 |
| POST | `/tasks` | Create a task from `{ "title": "Buy milk" }` | 201 |
| PUT | `/tasks/{id}` | Update `title` and/or `done` | 200 |
| DELETE | `/tasks/{id}` | Delete one task | 204 |

Errors use JSON:

- Invalid body: `400` with `{ "error": "..." }`
- Unknown task id: `404` with `{ "error": "Task 99 not found" }`

## Example curl output

```text
curl -i http://localhost:8000/tasks/1

HTTP/1.1 200 OK
server: uvicorn
content-type: application/json

{"id":1,"title":"Learn HTTP basics","done":true}
```

## Swagger UI screenshot

Open http://localhost:8000/docs after starting the server. Replace this placeholder with your real Swagger UI screenshot before final submission.

![Swagger UI placeholder](swagger-ui-placeholder.svg)

## In-memory storage note

Tasks are stored in a Python list, not a database. If you create or update tasks and then restart the server, the list resets to the three example tasks in `main.py`.

## AI vs me

The AI rematch code lives in `ai-version/` so the hand-built Stage 0-6 code stays untouched.

### Full prompt

```text
Build a Python FastAPI to-do API using only in-memory data. The API must start with three sample tasks shaped like { "id": 1, "title": "Example", "done": false }. Implement GET /, GET /health, GET /tasks, GET /tasks/{id}, POST /tasks, PUT /tasks/{id}, and DELETE /tasks/{id}.

Return 200 for reads and updates, 201 for create, and 204 with an empty body for delete. If a task id is missing, return 404 with { "error": "Task 99 not found" }. If create or update receives an empty or invalid body, return 400 with { "error": "..." }. POST /tasks requires a non-empty string title and always creates done: false. PUT /tasks/{id} can update title, done, or both; done must be a boolean. Add summaries/descriptions so /docs is useful. Do not use a database, file storage, authentication, or extra endpoints.
```

### Run result

The AI rematch version starts on port `8001` with:

```powershell
cd ai-version; python -m uvicorn main:app --port 8001
```

The Stage 4 checkpoint checks passed against the AI version: create returned `201`, reads returned `200`, missing ids returned `404`, invalid create returned `400`, update returned `200`, delete returned `204`, and `/docs` loaded.

### Concrete differences I found

1. My version finds a task object with `find_task()` and mutates it directly; the AI version finds the task index with `get_task_index()` and replaces the list item during update.
2. My version has separate helpers for `task_not_found()` and `bad_request()`; the AI version uses one shared `json_error()` helper for both `400` and `404`.
3. My version validates the create body inline, then validates update through `validate_update_body()`; the AI version adds a reusable `clean_title()` helper and uses it in both create and update.
4. The AI version adds explicit OpenAPI `responses` metadata for some error cases; my version relies mostly on route summaries, descriptions, and docstrings.

### What the AI did better

The AI version organized repeated validation into smaller helpers. I can explain it: `clean_title()` normalizes title validation, `get_task_index()` avoids searching twice when updating or deleting, and `json_error()` keeps error response formatting consistent.

### What it got wrong or quietly ignored

The first prompt was too vague about exact error formatting. An AI could easily use FastAPI's default `HTTPException`, which returns `{ "detail": "..." }`, or Pydantic's default `422` validation errors. The rematch prompt fixed that by explicitly requiring `400` and `404` responses with an `{ "error": "..." }` body.

### What my prompt forgot

My first prompt did not say whether `done` must be a strict boolean, whether extra request fields should be ignored, or whether error responses must use the same shape for every endpoint. The rematch prompt specified strict boolean validation and the exact JSON error shape.

### One-sentence rematch note

I improved the prompt by adding exact status codes, exact error JSON, in-memory-only storage, strict `done` validation, and Swagger documentation requirements.

## Git stages

This repo is committed stage-by-stage:

1. `Stage 0: hello server`
2. `Stage 1: root and health endpoints`
3. `Stage 2: read endpoints with 404`
4. `Stage 3: create with validation`
5. `Stage 4: full CRUD`
6. `Stage 5: Swagger UI`
7. `Stage 6: publish and docs`
8. `Stage 7: AI vs me`
