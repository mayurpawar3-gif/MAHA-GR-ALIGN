from backend.intelligence.structure.models import (
    StructuredDocument,
    Section,
    SectionType
)

from backend.intelligence.structure.patterns import (
    SECTION_PATTERNS
)


def detect_section(line: str):
    """
    Detect the section type for a given line.
    Uses keyword matching instead of strict regex.
    """

    normalized = line.replace(" ", "").strip()

    for section_name, keywords in SECTION_PATTERNS.items():

        for keyword in keywords:

            if keyword.replace(" ", "") in normalized:
                return section_name

    return None


class StructureDetector:

    def detect(self, clean_document):

        structured = StructuredDocument(
            document_id=clean_document.document.id
        )

        current_type = SectionType.HEADER
        current_title = "HEADER"
        current_text = []

        current_page = 1

        for page in clean_document.pages:

            current_page = page.number

            for line in page.text.split("\n"):

                line = line.strip()

                if not line:
                    continue

                # Detect if this line starts a new section
                section_name = detect_section(line)

                if section_name:

                    # Save previous section
                    structured.sections.append(

                        Section(
                            type=current_type,
                            title=current_title,
                            content="\n".join(current_text),
                            page_number=current_page
                        )

                    )

                    # Reset for new section
                    current_text = []

                    current_title = line

                    current_type = SectionType[section_name]

                # Always keep the current line
                current_text.append(line)

        # Save the final section
        structured.sections.append(

            Section(
                type=current_type,
                title=current_title,
                content="\n".join(current_text),
                page_number=current_page
            )

        )

        return structured