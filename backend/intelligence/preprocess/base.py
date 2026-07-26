from abc import ABC, abstractmethod

from backend.intelligence.core.models import CleanDocument


class BaseCleaner(ABC):
    """
    Every preprocessing stage must implement this interface.
    """

    @abstractmethod
    def clean(self, document: CleanDocument) -> CleanDocument:
        pass