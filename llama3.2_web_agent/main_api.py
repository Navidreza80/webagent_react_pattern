import json
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from core.agent import ReActWebAgent

app = FastAPI()
agent = ReActWebAgent()

# CORS
origins = ["http://localhost:3000", "http://127.0.0.1:3000"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request model
class AskRequest(BaseModel):
    question: str

@app.post("/ask")
async def ask(req: AskRequest):
    if not req.question.strip():
        raise HTTPException(status_code=400, detail="Question is empty")
    return agent.answer(req.question)

@app.get("/ask-stream")
async def ask_stream(q: str):
    agent = ReActWebAgent()
    
    def event_generator():
        for step in agent.answer_stream(q):
            yield json.dumps(step) + "\n"

    return StreamingResponse(event_generator(), media_type="application/json")