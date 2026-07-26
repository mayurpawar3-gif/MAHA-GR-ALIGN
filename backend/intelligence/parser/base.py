from abc import ABC, abstractmethod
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