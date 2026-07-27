import fitz
from pathlib import Path

from .base import BaseParser
from .exceptions import InvalidPDFError
from .models import Page, RawDocument


class PDFParser(BaseParser):

    def parse(self, path: Path) -> RawDocument:

        try:
            pdf = fitz.open(path)

        except Exception as exc:
            raise InvalidPDFError(str(exc)) from exc

        pages = []

        for page in pdf:

            text = page.get_text()

            pages.append(
                Page(
                    page_number=page.number + 1,
                    text=text,
                    char_count=len(text),
                )
            )

        return RawDocument(
            filename=path.name,
            total_pages=len(pages),
            metadata=pdf.metadata,
            pages=pages,
        )