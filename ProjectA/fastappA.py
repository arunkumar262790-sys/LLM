from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "ProjectA Server is Running"
    }

@app.post("/chat")
def chat(data: dict):

    question = data["message"]

    answer = f"You asked: {question}"

    return {
        "answer": answer
    }