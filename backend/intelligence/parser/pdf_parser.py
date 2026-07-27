<<<<<<< HEAD
import fitz
from pathlib import Path

from .base import BaseParser
from .exceptions import InvalidPDFError
from .models import Page, RawDocument
=======
import os
import uuid

import fitz

from backend.intelligence.parser.base import BaseParser
from backend.intelligence.core.models import Document, Page
from backend.intelligence.core.exceptions import ParserError
>>>>>>> origin/main


class PDFParser(BaseParser):

<<<<<<< HEAD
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
=======
    def parse(self, file_path: str) -> Document:

        try:

            pdf = fitz.open(file_path)

            pages = []

            for page_no, page in enumerate(pdf):

                text = page.get_text("text")

                pages.append(
                    Page(
                        number=page_no + 1,
                        text=text
                    )
                )

            pdf.close()

            return Document(
                id=str(uuid.uuid4()),
                filename=os.path.basename(file_path),
                pages=pages
            )

        except Exception as e:

            raise ParserError(str(e))
>>>>>>> origin/main
