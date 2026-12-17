from fastapi import FastAPI
import students
import chat

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to my Day 4 Project"}

@app.get("/health")
def health():
    return {"status": "Running"}

app.include_router(students.router)
app.include_router(chat.router)