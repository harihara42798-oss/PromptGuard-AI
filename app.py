from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field
from guard import inspect

app = FastAPI(title="PromptGuard AI", version="0.1.0")

class Prompt(BaseModel):
    text: str = Field(min_length=1,max_length=12000)

@app.get("/",response_class=HTMLResponse)
def dashboard():
    return Path(__file__).with_name("index.html").read_text(encoding="utf-8")

@app.post("/inspect")
def screen(prompt: Prompt):
    try:
        return inspect(prompt.text)
    except ValueError as exc:
        raise HTTPException(status_code=400,detail=str(exc)) from exc
