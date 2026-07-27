from dataclasses import dataclass, field
from typing import List, Dict, Any
from datetime import datetime


@dataclass
class Page:
    """
    Represents a single page extracted from a PDF.
    """
    number: int
    text: str


@dataclass
class Document:
    """
    Raw document produced by the parser.
    """

    id: str
    filename: str

    pages: List[Page]

    language: str = "unknown"

    metadata: Dict[str, Any] = field(default_factory=dict)

    created_at: datetime = field(default_factory=datetime.utcnow)

    @property
    def page_count(self):
        return len(self.pages)

    @property
    def full_text(self):

        return "\n".join(page.text for page in self.pages)
    
from dataclasses import dataclass
from typing import List


@dataclass
class CleanDocument:
    """
    Document after preprocessing.
    """

    document: Document

    pages: List[Page]

    cleaning_steps: List[str]

    @property
    def page_count(self):
        return len(self.pages)

    @property
    def full_text(self):
        return "\n".join(page.text for page in self.pages)

@dataclass
class Section:
    """
    Structured section inside a GR.
    """

    title: str
    content: str
    page_number: int


@dataclass
class StructuredDocument:
    """
    Document after structure detection.
    """

    document: Document

    subject: str = ""

    department: str = ""

    gr_number: str = ""

    issue_date: str = ""

    sections: List[Section] = field(default_factory=list)


@dataclass
class Chunk:
    """
    Atomic retrieval unit.
    """

    id: str

    text: str

    metadata: Dict[str, Any]

    embedding: List[float] | None = None