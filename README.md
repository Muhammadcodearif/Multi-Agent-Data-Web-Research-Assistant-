# Multi-Agent Data & Web Research Assistant

Python 3.11+ reference implementation with LangGraph supervisor routing, MCP stdio workers, PostgreSQL read-only SQL, Playwright extraction, ChromaDB retrieval and LangSmith evaluation.

## Setup

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m playwright install chromium
cp .env.example .env
# Windows: copy .env.example .env
# Add OPENAI_API_KEY to .env
 docker compose up -d
python -m app.rag data/policy.txt
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```
Open http://127.0.0.1:8000 or /docs for API testing. Chroma may download its default embedding model on first use.

## Example questions
- What is total sales revenue by region?
- Summarize https://example.com
- What is the research policy in local documents?
- Compare total sales revenue by region with the research policy in local documents.

## Evaluation
Set LANGSMITH_API_KEY and LANGSMITH_TRACING=true in .env. Run `python -m app.evaluate`. The three seed cases measure exact worker-set match and a simple evidence/fact-match completion proxy, not human-validated answer quality. Expand the dataset before reporting metrics. Run `python -m pytest` for SQL validation tests.

## Design
Supervisor -> selected workers -> synthesis. SQL retries up to three attempts using error feedback. Web retries each URL twice. RAG grades relevance and rewrites queries up to three times. Failed workers produce explicit evidence records; synthesis uses available successful evidence. No cross-worker replanning or streaming. Web extraction requires explicit URLs and a trusted host allowlist (WEB_ALLOWED_HOSTS). No search-engine discovery. Only local UTF-8 text ingestion is included. Use synthetic or authorized data. For production add authentication, isolated network egress, DNS/IP validation, secret redaction, stricter SQL function controls, dependency locking and monitoring. LangSmith traces may contain research content. Local development only; do not expose publicly.

## Verification status
Source syntax checked; dependencies, live model calls, database, browser, MCP integration and evaluation have not been executed in the generation environment. No measured accuracy is claimed.

## Publish
Create an empty GitHub repository, then run `git init`, `git add .`, `git commit -m "Initial multi-agent research assistant"`, `git branch -M main`, `git remote add origin YOUR_REPOSITORY_URL`, and `git push -u origin main`. Never commit .env.
