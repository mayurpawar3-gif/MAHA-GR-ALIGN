from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class Page:
    """Represents a single page extracted from a document."""

    page_number: int
    text: str
    char_count: int


@dataclass(slots=True)
class RawDocument:
    """Represents the parsed document before preprocessing."""

    filename: str
    total_pages: int
    metadata: dict[str, Any] = field(default_factory=dict)
    pages: list[Page] = field(default_factory=list)

    @property
    def text(self) -> str:
        """Return the concatenated document text."""
        return "\n\n".join(page.text for page in self.pages)