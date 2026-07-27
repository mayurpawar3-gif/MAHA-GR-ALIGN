from .exceptions import UnsupportedFormatError
from .pdf_parser import PDFParser


class ParserFactory:

    @staticmethod
    def create(file_type: str):

        file_type = file_type.lower()

        if file_type == "pdf":
            return PDFParser()

        raise UnsupportedFormatError(file_type)