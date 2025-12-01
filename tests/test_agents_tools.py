"""Smoke tests for agents and tools."""

from src.agents import BaseAgent, EmailAgent, ResearchAgent, TaskAgent
from src.tools import WebSearch, DocumentLoader
from src.memory import Memory


def test_base_agent():
    agent = BaseAgent("TestAgent")
    assert agent.name == "TestAgent"
    agent.add_message("user", "hello")
    assert len(agent.messages) == 1
    assert agent.messages[0]["role"] == "user"


def test_email_agent():
    agent = EmailAgent()
    result = agent.draft_email("test@example.com", "Test", "Content")
    assert "drafted" in result
    assert len(agent.drafts) == 1
    result = agent.send_email(0)
    assert "Test" in result


def test_research_agent():
    agent = ResearchAgent()
    result = agent.search("test query")
    assert "search results" in result.lower() or "Search" in result
    summary = agent.summarize("Some long text")
    assert len(summary) > 0
    agent.take_notes("Note 1")
    assert len(agent.research_notes) == 1


def test_task_agent():
    agent = TaskAgent()
    result = agent.plan_task("test objective")
    assert "plan" in result.lower() or "Plan" in result
    agent.add_task("Task 1", "Description")
    assert len(agent.tasks) == 1
    assert agent.tasks[0]["status"] == "pending"
    agent.complete_task(0)
    assert agent.tasks[0]["status"] == "completed"


def test_web_search():
    search = WebSearch()
    results = search.search("test", num_results=3)
    assert len(results) == 3
    assert all("title" in r and "url" in r for r in results)
    extracted = search.search_and_extract("test")
    assert "summary" in extracted


def test_document_loader():
    loader = DocumentLoader()
    # test non-existent file
    result = loader.load("/nonexistent/path.txt")
    assert "not found" in result or "Error" in result
    # test markdown parsing
    md = "# Section1\nContent\n# Section2\nMore"
    sections = loader.parse_markdown(md)
    assert "Section1" in sections or len(sections) > 0
    # test summarize
    summary = loader.summarize("This is a test document", max_chars=10)
    assert len(summary) <= 13  # 10 + "..."


def test_memory():
    mem = Memory()
    mem.remember("fact1", term="short")
    mem.remember("fact2", term="long")
    assert len(mem.recall("short")) == 1
    assert len(mem.recall("long")) == 1
    mem.clear("short")
    assert len(mem.recall("short")) == 0
