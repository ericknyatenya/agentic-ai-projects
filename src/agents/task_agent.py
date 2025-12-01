"""General task execution agent."""

from .base_agent import BaseAgent


class TaskAgent(BaseAgent):
    """Agent for executing general tasks and workflows."""

    def __init__(self, name: str = "TaskAgent", model: str = "gpt-3.5-turbo"):
        super().__init__(name, model)
        self.tasks = []

    def plan_task(self, objective: str) -> str:
        """Plan a task given an objective."""
        return f"[{self.name}] Plan for: {objective}"

    def execute_step(self, step: str) -> str:
        """Execute a single step."""
        return f"[{self.name}] Executed: {step}"

    def add_task(self, title: str, description: str):
        """Add a task to the queue."""
        task = {"title": title, "description": description, "status": "pending"}
        self.tasks.append(task)
        return f"Task added: {title}"

    def complete_task(self, task_idx: int) -> str:
        """Mark a task as complete."""
        if 0 <= task_idx < len(self.tasks):
            self.tasks[task_idx]["status"] = "completed"
            return f"Task completed: {self.tasks[task_idx]['title']}"
        return f"Task {task_idx} not found"
