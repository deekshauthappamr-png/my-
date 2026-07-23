import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from fastapi import FastAPI

app = FastAPI(
    title="Free Claude Code",
    description="Free Claude Code deployment",
)


@app.get("/")
async def root():
    return {
        "status": "running",
        "message": "Free Claude Code API is deployed",
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}
