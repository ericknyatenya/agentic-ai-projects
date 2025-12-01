# Docker deployment stub
# Build with: docker build -t agentic-ai-projects .
# Run with: docker run -p 8000:8000 agentic-ai-projects

FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .

CMD ["uvicorn", "api.agent_api:app", "--host", "0.0.0.0", "--port", "8000"]
