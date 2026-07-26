import os
import uuid

import fitz

from backend.intelligence.parser.base import BaseParser
from backend.intelligence.core.models import Document, Page
from backend.intelligence.core.exceptions import ParserError


class PDFParser(BaseParser):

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