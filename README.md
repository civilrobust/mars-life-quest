# Mars Life Quest

An AI-powered Mars biosignature mapping system built on:

- **Llama 3.1 8B** — local LLM running on RTX 5080 via Ollama
- **FastAPI** — Python backend serving the map and LLM queries
- **NASA data** — real Mars surface features, mineral deposits, water signatures
- **Unsloth** — fine-tuning pipeline on astrobiology literature (Phase 3)

## Features
- Interactive Mars terrain map with biosignature overlays
- Click any feature for real-time AI analysis powered by Llama
- Layers: water signatures, hydrothermal vents, lava tubes, mineral deposits
- Life probability scoring per zone

## Stack
- Backend: FastAPI + Ollama + Python
- Frontend: HTML/CSS/JS canvas map
- Model: Llama 3.1 8B (local, GPU-accelerated)
- Hardware: NVIDIA RTX 5080, 64GB RAM

## Setup
```bash
pip install fastapi uvicorn httpx python-dotenv
uvicorn backend.main:app --reload --port 8000
