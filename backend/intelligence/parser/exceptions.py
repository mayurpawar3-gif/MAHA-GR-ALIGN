class ParserError(Exception):
    """Base parser exception."""


class InvalidPDFError(ParserError):
    """Raised when the PDF cannot be parsed."""


class UnsupportedFormatError(ParserError):
    """Raised for unsupported document formats."""


class DocumentReadError(ParserError):
    """Raised when the document cannot be read."""