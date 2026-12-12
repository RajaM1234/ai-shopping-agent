from fastapi import FastAPI

app = FastAPI(
    title="AI Shopping Agent",
    description="An intelligent multi-marketplace shopping assistant",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Shopping Agent",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }