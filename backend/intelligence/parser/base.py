from abc import ABC, abstractmethod
<<<<<<< HEAD
from pathlib import Path

from .models import RawDocument


class BaseParser(ABC):
    """Abstract parser interface."""

    @abstractmethod
    def parse(self, path: Path) -> RawDocument:
        """Parse a document."""
        raise NotImplementedError   
=======
from backend.intelligence.core.models import Document


class BaseParser(ABC):
    """
    Base interface for every parser.
    """

    @abstractmethod
    def parse(self, file_path: str) -> Document:
        """
        Parse a file and return a Document.
        """
        raise NotImplementedError
>>>>>>> origin/main
