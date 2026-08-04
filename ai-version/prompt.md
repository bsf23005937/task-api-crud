# AI rematch prompts

## First prompt

Build a small Python FastAPI server for a to-do list. Keep the data in memory, not in a database. Add endpoints to describe the API, check health, list tasks, get one task, create a task, update a task, and delete a task. Use JSON request and response bodies, include Swagger UI support through FastAPI, and make sure errors use clear JSON messages.

## Improved rematch prompt

Build a Python FastAPI to-do API using only in-memory data. The API must start with three sample tasks shaped like `{ "id": 1, "title": "Example", "done": false }`. Implement `GET /`, `GET /health`, `GET /tasks`, `GET /tasks/{id}`, `POST /tasks`, `PUT /tasks/{id}`, and `DELETE /tasks/{id}`.

Return `200` for reads and updates, `201` for create, and `204` with an empty body for delete. If a task id is missing, return `404` with `{ "error": "Task 99 not found" }`. If create or update receives an empty or invalid body, return `400` with `{ "error": "..." }`. `POST /tasks` requires a non-empty string `title` and always creates `done: false`. `PUT /tasks/{id}` can update `title`, `done`, or both; `done` must be a boolean. Add summaries/descriptions so `/docs` is useful. Do not use a database, file storage, authentication, or extra endpoints.

## Rematch note

The first prompt was too loose about exact error status codes and error body shape. The improved prompt explicitly required `400`, `404`, `{ "error": "..." }`, strict boolean validation for `done`, and no database or file storage.
