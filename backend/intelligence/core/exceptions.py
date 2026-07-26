class IntelligenceEngineError(Exception):
    """Base Exception."""


class ParserError(IntelligenceEngineError):
    """Parser failed."""


class OCRFailure(IntelligenceEngineError):
    """OCR failed."""


class StructureDetectionError(IntelligenceEngineError):
    """Structure detector failed."""


class ChunkingError(IntelligenceEngineError):
    """Chunking failed."""