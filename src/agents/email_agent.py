"""Email composition and management agent."""

from .base_agent import BaseAgent


class EmailAgent(BaseAgent):
    """Agent specialized in email tasks: compose, send, draft, etc."""

    def __init__(self, name: str = "EmailAgent", model: str = "gpt-3.5-turbo"):
        super().__init__(name, model)
        self.drafts = []

    def draft_email(self, recipient: str, subject: str, body: str) -> str:
        """Draft an email."""
        draft = {"recipient": recipient, "subject": subject, "body": body}
        self.drafts.append(draft)
        return f"Email drafted to {recipient}: {subject}"

    def refine_email(self, draft_idx: int, instructions: str) -> str:
        """Refine a draft based on instructions."""
        if 0 <= draft_idx < len(self.drafts):
            return f"[{self.name}] Refining draft {draft_idx} with: {instructions}"
        return f"Draft {draft_idx} not found"

    def send_email(self, draft_idx: int) -> str:
        """Send a drafted email (placeholder)."""
        if 0 <= draft_idx < len(self.drafts):
            d = self.drafts[draft_idx]
            return f"(stub) Email sent to {d['recipient']} with subject: {d['subject']}"
        return f"Draft {draft_idx} not found"
