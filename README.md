# Favourite AI with API

A simple web application that lets you ask questions to multiple AI providers in one place.

## Features

- **Multi-Provider Support**: Seamlessly switch between Gemini, Groq, and HuggingFace AI models
- **Easy-to-Use Interface**: Clean, intuitive web UI for asking questions
- **Logging**: Tracks all queries and responses in a database
- **FastAPI Backend**: High-performance async Python backend
- **CORS Enabled**: Ready for frontend integration

## Supported Providers

- **Google Gemini**
- **Groq**
- **HuggingFace**

## Setup

### Prerequisites
- Python 3.8+
- API keys for your preferred AI providers

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd "Favourite AI with API"
```

2. Install dependencies:
```bash
pip install -r backend/requirements.txt
```

3. Create a `.env` file in the root directory of the project with your API keys:
```
GEMINI_API_KEY=your_key_here
GROQ_API_KEY=your_key_here
HUGGINGFACE_API_KEY=your_key_here
```

4. Start the backend server:
```bash
cd backend
uvicorn main:app --reload --port 8000
```

5. Open `frontend/index.html` in your browser

## API Endpoints

- `GET /models` - Returns available models from all providers
- `POST /ask` - Submit a question and get an AI response

## Project Structure

```
backend/
  main.py           - FastAPI application
  providers/        - AI provider integrations
  models.py         - Pydantic request/response models
  db.py             - Database operations
  config.py         - Configuration and API keys
frontend/
  index.html        - Web interface
  styles.css        - Styling
```

## Application view

This is how the Q&A section looks in the app.

![App Screenshot](image.png)

## Author

Michael Alon Uzan
