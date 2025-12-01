"""Research and information gathering agent."""

from .base_agent import BaseAgent


class ResearchAgent(BaseAgent):
    """Agent specialized in research: gather info, summarize, compare."""

    def __init__(self, name: str = "ResearchAgent", model: str = "gpt-3.5-turbo"):
        super().__init__(name, model)
        self.research_notes = []

    def search(self, query: str) -> str:
        """Search for information (placeholder)."""
        return f"[{self.name}] Search results for: {query}"

    def summarize(self, text: str) -> str:
        """Summarize given text."""
        summary = f"Summary: {text[:50]}..." if len(text) > 50 else text
        return summary

    def compare(self, item_a: str, item_b: str) -> str:
        """Compare two items."""
        return f"[{self.name}] Comparing {item_a} vs {item_b}"

    def take_notes(self, note: str):
        """Take research notes."""
        self.research_notes.append(note)
        return f"Note recorded: {note[:50]}..."
