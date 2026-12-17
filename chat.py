from fastapi import APIRouter

router = APIRouter()

@router.get("/chat")
def chatbot(message: str):

    if message.lower() == "hello":
        reply = "Hello! How are you?"

    elif message.lower() == "hi":
        reply = "Hi! Welcome."

    elif message.lower() == "bye":
        reply = "Goodbye!"

    else:
        reply = "Sorry, I don't understand."

    return {
        "your_message": message,
        "bot_reply": reply
    }