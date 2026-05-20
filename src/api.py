from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from src.agent_runner import run_agent

PROJECT_ROOT = Path(__file__).resolve().parent.parent
FRONTEND_ROOT = PROJECT_ROOT / "frontend"

app = FastAPI(title="Travel Agent")


class ChatRequest(BaseModel):
    prompt: str


@app.post("/api/chat")
def chat(request: ChatRequest) -> dict:
    prompt = request.prompt.strip()
    if not prompt:
        raise HTTPException(status_code=400, detail="请输入旅行请求。")
    return run_agent(prompt)


app.mount("/", StaticFiles(directory=FRONTEND_ROOT, html=True), name="frontend")
