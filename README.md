# Video Fact Checker

Video Fact Checker is a hackathon project that analyzes claims made in YouTube videos and returns a veracity assessment (`Validada`, `Refutada`, or `Inconclusiva`).

The pipeline transcribes the video, extracts relevant claims, searches supporting evidence, and produces a final verdict for each claim.

## What It Does

- Accepts a YouTube URL.
- Transcribes the video content.
- Extracts and filters factual claims with LLM agents.
- Searches for external evidence (Google Fact Check API first, Tavily fallback).
- Returns a structured analysis with claim status and reasoning.

## Tech Stack

- Python + FastAPI (backend API)
- LangGraph + LangChain (agent orchestration)
- OpenAI + Google GenAI integrations
- Google Fact Check Tools API
- Tavily Search API
- Static HTML/CSS/JS frontend

## Project Structure

- `src/app.py`: FastAPI app and `/analyze` endpoint.
- `src/graph.py`: main LangGraph workflow.
- `src/utils/transcription.py`: YouTube transcript extraction.
- `src/utils/fact_checker.py`: Google Fact Check API client.
- `src/utils/search.py`: Tavily-based search fallback.
- `src/frontend/index.html`: input page.
- `src/frontend/analysis.html`: result page.
- `.env.example`: environment variable template.

## Prerequisites

- Python 3.11+ (3.12 recommended)
- `pip`
- API keys:
  - OpenAI API key
  - Google Fact Check API key
  - Tavily API key
  - (Optional but recommended) Google GenAI API key

## Setup

1. Clone and enter the repository:

   ```bash
   git clone https://github.com/pedroarthurob/VideoFactChecker.git
   cd contraDesinfo
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create `.env` from `.env.example` and add your real keys:

   ```bash
   cp .env.example .env
   ```

   Suggested `.env` variables:

   ```env
   OPENAI_API_KEY="your_openai_key"
   FACT_CHECKER_API_KEY="your_google_fact_check_key"
   TAVILY_API_KEY="your_tavily_key"
   GOOGLE_API_KEY="your_google_genai_key"
   ```

## Running the Project

### 1) Start the backend (FastAPI)

From the project root:

```bash
uvicorn src.app:app --reload --port 8000
```

API will be available at:

- `http://localhost:8000/analyze?url=<YOUTUBE_URL>&language=pt`

### 2) Start the frontend (static HTML)

In another terminal:

```bash
cd src/frontend
python -m http.server 5500
```

Open:

- `http://localhost:5500/index.html`

Paste a YouTube URL, click **Analisar**, and the frontend will call the backend at `http://localhost:8000/analyze`.

## Example API Request

```bash
curl "http://localhost:8000/analyze?url=https://www.youtube.com/shorts/hFd-tP3I9hw&language=pt"
```

## Notes and Limitations

- Current frontend is configured to call backend at `localhost:8000`.
- Best results are currently in Portuguese (`language=pt`).
- The project was built quickly in a hackathon, so error handling can be improved.

## Security

- Never commit `.env`.
- Keep only placeholders in `.env.example`.
- Revoke and rotate any key that was ever exposed publicly.

## Roadmap Ideas

- Better error handling and user feedback.
- Caching for transcripts and fact-check results.
- Improved multilingual support.
- Deployment with Docker + cloud hosting.
- Automated tests for endpoint and agent pipeline.

