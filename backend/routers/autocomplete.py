from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
router = APIRouter(tags=["ai"])
class AIRequest(BaseModel):
    prompt: str

@router.post("/ask-ai")
async def ask_ai(data: AIRequest):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful coding assistant."},
                {"role": "user", "content": data.prompt},
            ]
        )

        answer = response.choices[0].message.content
        return {"response": answer}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
