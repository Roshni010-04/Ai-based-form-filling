from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS (React se call allow karne ke liye)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    # Abhi demo ke liye hardcoded response
    return {
        "hcp_name": "Dr. Smith",
        "interaction_type": "Meeting",
        "date": "2025-11-29",
        "time": "19:36",
        "topics": "Product X efficacy",
        "sentiment": "Positive",
        "materials": "Brochures"
    }
