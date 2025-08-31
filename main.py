from fastapi import FastAPI
from pydantic import BaseModel
import ollama

app = FastAPI()

class GenerateRequest(BaseModel):
    prompt: str
    model: str = "codellama"

class LLMService:
    def __init__(self, model="codellama"):
        self.model = model

    def generate(self, prompt: str, model: str | None = None):
        model = model or self.model
        response = ollama.chat(model=model, messages=[{"role": "user", "content": prompt}])
        return response.get("message", {}).get("content", "")

llm_service = LLMService()

@app.post("/generate")
def generate(data: GenerateRequest):
    answer = llm_service.generate(data.prompt, model=data.model)
    return {"response": answer}
