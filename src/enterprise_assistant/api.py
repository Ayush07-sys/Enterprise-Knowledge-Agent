
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from src.enterprise_assistant.agent import ask_agent


app = FastAPI(
    title="Northstar Technologies Enterprise AI Assistant",
    description=(
        "API for the Northstar Enterprise Knowledge "
        "and Agentic AI Assistant."
    ),
    version="1.0.0"
)


class ChatRequest(BaseModel):
    question: str = Field(
        min_length=1,
        max_length=2000,
        description="Question for the enterprise AI assistant."
    )


class ChatResponse(BaseModel):
    question: str
    answer: str
    status: str


@app.get("/")
def root():
    return {
        "message": "Northstar Enterprise AI Assistant API",
        "documentation": "/docs",
        "health": "/health"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Northstar Enterprise AI Assistant"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    try:
        answer = ask_agent(question)

        if not answer:
            raise HTTPException(
                status_code=500,
                detail="The assistant returned an empty response."
            )

        return ChatResponse(
            question=question,
            answer=answer,
            status="success"
        )

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Assistant processing failed: {str(error)}"
        ) from error
