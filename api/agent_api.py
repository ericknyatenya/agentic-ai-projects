"""FastAPI endpoint for agent orchestration."""

from fastapi import FastAPI
from pydantic import BaseModel

from src.agents import EmailAgent, ResearchAgent, TaskAgent
from src.tools import WebSearch, DocumentLoader


class AgentRequest(BaseModel):
    agent_type: str  # "email", "research", or "task"
    action: str
    params: dict = {}


class AgentResponse(BaseModel):
    agent: str
    action: str
    result: str


app = FastAPI(title="agentic-ai-projects API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/agent/execute", response_model=AgentResponse)
def execute_agent(req: AgentRequest):
    """Execute an agent action."""
    if req.agent_type == "email":
        agent = EmailAgent()
        if req.action == "draft":
            result = agent.draft_email(
                recipient=req.params.get("recipient", "user@example.com"),
                subject=req.params.get("subject", "Subject"),
                body=req.params.get("body", "Body"),
            )
        elif req.action == "send":
            result = agent.send_email(req.params.get("draft_idx", 0))
        else:
            result = "Unknown email action"

    elif req.agent_type == "research":
        agent = ResearchAgent()
        if req.action == "search":
            result = agent.search(req.params.get("query", ""))
        elif req.action == "summarize":
            result = agent.summarize(req.params.get("text", ""))
        else:
            result = "Unknown research action"

    elif req.agent_type == "task":
        agent = TaskAgent()
        if req.action == "plan":
            result = agent.plan_task(req.params.get("objective", ""))
        elif req.action == "add":
            result = agent.add_task(req.params.get("title", ""), req.params.get("description", ""))
        else:
            result = "Unknown task action"

    else:
        result = f"Unknown agent type: {req.agent_type}"

    return AgentResponse(agent=req.agent_type, action=req.action, result=result)


@app.get("/tools")
def list_tools():
    """List available tools."""
    return {
        "tools": [
            {"name": "WebSearch", "description": "Search the web"},
            {"name": "DocumentLoader", "description": "Load and parse documents"},
        ]
    }
