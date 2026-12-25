from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from agent import ask

app = FastAPI()


class Question(BaseModel):
    text: str = Field(min_length=1, max_length=500)


@app.get("/")
def home():
    return FileResponse("index.html")


@app.post("/chat")
def chat(question: Question):
    try:
        return {"answer": ask(question.text)}
    except Exception as error:
        print(error)
        raise HTTPException(503, "The agent is busy. Try again in a minute.")