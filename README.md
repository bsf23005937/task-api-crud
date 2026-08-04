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

## Git stages

This repo is committed stage-by-stage:

1. `Stage 0: hello server`
2. `Stage 1: root and health endpoints`
3. `Stage 2: read endpoints with 404`
4. `Stage 3: create with validation`
5. `Stage 4: full CRUD`
6. `Stage 5: Swagger UI`
7. `Stage 6: publish and docs`
