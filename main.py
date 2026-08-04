from fastapi import FastAPI

app = FastAPI(title="Task API", version="1.0")


@app.get("/")
def hello_server():
    """Return a simple hello message for the first server checkpoint."""
    return {"message": "Hello from Task API"}
