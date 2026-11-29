from fastapi import FastAPI
from google import genai
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

# Create FastAPI application
app = FastAPI()

# Create Gemini client
client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

# Health check endpoint
@app.get("/")
def home():
    return {
        "message": "ProjectB Server Running"
    }

# Chat endpoint
@app.post("/chat")
def chat(data: dict):

    question = data["message"]

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=question
    )

    return {
        "answer": response.text
    }