from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from backend.services.ai_service import get_ai_response


router = APIRouter()


class ChatRequest(BaseModel):
    message: str


@router.post("/chat")
def chat(request: ChatRequest):

    try:

        print("\n==============================")
        print("CHAT REQUEST")
        print("==============================")

        print("Message:", request.message)

        response = get_ai_response(
            request.message
        )

        print("AI Response:", response)

        return {
            "reply": response
        }

    except Exception as e:

        print("\n==============================")
        print("CHAT ERROR")
        print("==============================")

        print(type(e).__name__)
        print(str(e))

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )