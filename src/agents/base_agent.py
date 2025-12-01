"""Base agent class."""


class BaseAgent:
    """Minimal agent interface with state and tool execution."""

    def __init__(self, name: str, model: str = "gpt-3.5-turbo"):
        self.name = name
        self.model = model
        self.messages = []

    def add_message(self, role: str, content: str):
        """Add message to conversation history."""
        self.messages.append({"role": role, "content": content})

    def think(self, prompt: str) -> str:
        """Think/plan step. Placeholder: return prompt as-is."""
        return f"[{self.name}] Thinking: {prompt}"

    def act(self, tool_name: str, *args, **kwargs) -> str:
        """Execute a tool. Placeholder."""
        return f"[{self.name}] Used tool {tool_name}"

    def observe(self, observation: str):
        """Observe tool result."""
        self.add_message("observation", observation)

    def reset(self):
        """Reset agent state."""
        self.messages = []
