"""Memory management for agents."""


class Memory:
    """Simple agent memory store."""

    def __init__(self):
        self.short_term = []  # recent interactions
        self.long_term = []   # important facts

    def remember(self, fact: str, term: str = "short"):
        """Store a memory."""
        if term == "short":
            self.short_term.append(fact)
        elif term == "long":
            self.long_term.append(fact)

    def recall(self, term: str = "short") -> list:
        """Recall memories."""
        if term == "short":
            return self.short_term[-10:]  # return last 10
        elif term == "long":
            return self.long_term
        return []

    def clear(self, term: str = "short"):
        """Clear memories."""
        if term == "short":
            self.short_term = []
        elif term == "long":
            self.long_term = []
