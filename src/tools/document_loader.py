"""Document loading and parsing tool."""

from pathlib import Path


class DocumentLoader:
    """Load and parse documents (txt, md, pdf stub)."""

    def load(self, file_path: str) -> str:
        """Load a document by file path.

        Args:
            file_path: path to document

        Returns:
            Document content as string
        """
        p = Path(file_path)
        if not p.exists():
            return f"(stub) Document not found: {file_path}"
        try:
            return p.read_text(encoding="utf-8")
        except Exception as e:
            return f"(stub) Error loading {file_path}: {e}"

    def parse_markdown(self, content: str) -> dict:
        """Parse markdown content into sections."""
        lines = content.split("\n")
        sections = {}
        current_section = "preamble"
        for line in lines:
            if line.startswith("# "):
                current_section = line[2:].strip()
                sections[current_section] = []
            else:
                if current_section not in sections:
                    sections[current_section] = []
                sections[current_section].append(line)
        return sections

    def summarize(self, content: str, max_chars: int = 200) -> str:
        """Summarize document content."""
        return content[:max_chars] + ("..." if len(content) > max_chars else "")
