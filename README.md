# agentic-ai-projects

Scaffold for building LLM-powered agents with tool use, memory, and multi-agent orchestration.

## Contents

- `src/agents/` — BaseAgent, EmailAgent, ResearchAgent, TaskAgent
- `src/tools/` — WebSearch, DocumentLoader
- `src/memory/` — agent memory management
- `api/agent_api.py` — FastAPI endpoint for agent execution
- `notebooks/` — examples of agent usage and tool pipelines
- `deployments/` — Docker and Render deployment configs (stubs)

## Quickstart (dev)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run the API:

```bash
PYTHONPATH=. uvicorn api.agent_api:app --reload --port 8000
```

## Examples

### EmailAgent

```python
from src.agents import EmailAgent
agent = EmailAgent()
agent.draft_email('alice@example.com', 'Subject', 'Body')
agent.send_email(0)
```

### ResearchAgent

```python
from src.agents import ResearchAgent
agent = ResearchAgent()
agent.search('topic')
agent.take_notes('important finding')
```

### TaskAgent

```python
from src.agents import TaskAgent
agent = TaskAgent()
agent.plan_task('objective')
agent.add_task('task title', 'description')
```

### Tools

```python
from src.tools import WebSearch, DocumentLoader
search = WebSearch()
search.search('query')

loader = DocumentLoader()
content = loader.load('file.txt')
sections = loader.parse_markdown(content)
```

## License

MIT (see `LICENSE`)
