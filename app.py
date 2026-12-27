from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from agent import ask

app = FastAPI()


class Question(BaseModel):
    text: str = Field(min_length=1, max_length=500)
    previous_id: str | None = None


@app.get("/")
def home():
    return FileResponse("index.html")


@app.post("/chat")
def chat(question: Question):
    try:
        answer, new_id = ask(question.text, question.previous_id)
        return {"answer": answer, "id": new_id}
    except Exception as error:
        print(error)
        raise HTTPException(503, "The agent is busy. Try again in a minute.")