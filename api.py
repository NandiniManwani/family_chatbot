from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

with open("family_data.txt", "r") as file:
    family_info = file.read()


class Question(BaseModel):
    question: str


@app.post("/ask")
def ask_family(question: Question):

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": family_info
            },
            {
                "role": "user",
                "content": question.question
            }
        ]
    )

    return {
        "answer": response.choices[0].message.content
    }
