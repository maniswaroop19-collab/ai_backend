from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI
import os

app = FastAPI()

# OpenAI API Key
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

# Input model
class Question(BaseModel):
    question: str

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Backend running"}

@app.post("/ask")
def ask(data: Question):

    prompt = f"""
Explain the following term for students:

1. Definition (1–2 sentences)
2. Explanation (3–4 sentences)
3. Daily Life Example
4. Summary (2 lines)

Term: {data.question}
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        answer = response.choices[0].message["content"]

        return {"answer": answer}

    except Exception as e:
        return {"error": str(e)}
