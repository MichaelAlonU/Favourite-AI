# Multi-Provider AI Gateway

> A production-style backend project demonstrating AI provider orchestration, fallback strategies, and caching.

A backend-focused system that routes user queries across multiple AI providers through a unified interface, with built-in fallback, caching, and latency tracking.

---

## Key Features

- Multi-provider support (Gemini, Groq, HuggingFace)
- Automatic fallback on provider failure
- In-memory caching to reduce latency and cost
- Latency measurement for each request
- IP-based rate limiting

---

## Architecture

```
Client
  ↓
/ask (API - main.py)
  ↓
AI Service (core logic)
  ├── Cache check
  ├── Provider call
  ├── Fallback handling
  ↓
Response
```

### Design Decisions

- Separation of concerns (API vs business logic)
- Provider abstraction layer
- Dictionary-based routing (clean and scalable)
- Synchronous design for simplicity and clarity

---

## Installation

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd multi-provider-ai-gateway
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Create `.env` file
```env
GEMINI_API_KEY=your_key_here
GROQ_API_KEY=your_key_here
HUGGINGFACE_API_KEY=your_key_here
```

### 4. Run the server
```bash
uvicorn main:app --reload --port 8000
```

### 5. Open the frontend
Open `index.html` in your browser

---

## API

### GET /models
Returns available providers and models

### POST /ask
```json
{
  "provider": "gemini",
  "model": "model-name",
  "question": "Your question here"
}
```

---

## Frontend

A lightweight interface to:
- Select provider and model
- Send queries
- View responses with:
  - Provider used
  - Latency
  - Cache indication
  - Fallback indication

---

## Example Flow

1. User submits a question  
2. System checks cache  
3. If cache miss → calls selected provider  
4. If provider fails → fallback to another provider  
5. Returns response with metadata  

---

## Future Improvements

- Redis-based caching (persistent & scalable)
- Async request handling
- Request history & analytics
- Smarter fallback strategies
- User-based rate limiting

---

## Tech Stack

- FastAPI (Python)
- HTML / CSS / JavaScript
- Axios

---

## Demo

Shows:
- Provider selection
- Response latency
- Cache hit on repeated query

![Demo](demo.gif)
- Add Loom link here  

---

## Notes

This project focuses on backend architecture and system design rather than frontend complexity.

## Author

Michael Alon Uzan
