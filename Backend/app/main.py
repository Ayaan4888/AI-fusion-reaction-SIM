from fastapi import FastAPI

app = FastAPI(
    title="AI Driven Nuclear Fusion Optimization and Simulation",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Backend is running successfully!"
    }