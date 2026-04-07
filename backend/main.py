from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import httpx
import os

app = FastAPI(title="Mars Life Quest API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

OLLAMA_URL = "http://localhost:11434/api/generate"
FRONTEND = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../frontend/index.html")

@app.get("/")
async def serve_map():
    return FileResponse(FRONTEND)

@app.get("/api/query")
async def query_mars(feature: str, question: str = None):
    prompt = f"""You are a Mars astrobiology expert. Answer concisely in 3-4 sentences.
    Feature: {feature}
    Question: {question or f'Why is {feature} a priority location for finding life on Mars? What biosignatures are present?'}"""
    async with httpx.AsyncClient(timeout=60) as client:
        response = await client.post(OLLAMA_URL, json={
            "model": "llama3.1:8b",
            "prompt": prompt,
            "stream": False
        })
        data = response.json()
        return {"feature": feature, "analysis": data["response"]}

@app.get("/health")
async def health():
    return {"status": "online", "model": "llama3.1:8b"}
