from abc import ABC, abstractmethod
from pathlib import Path

from .models import RawDocument


class BaseParser(ABC):
    """Abstract parser interface."""

    @abstractmethod
    def parse(self, path: Path) -> RawDocument:
        """Parse a document."""
        raise NotImplementedError   