import re

from backend.intelligence.knowledge.models import GRMetadata


class MetadataExtractor:

    DEPARTMENT_PATTERN = re.compile(
        r"(.+?विभाग)"
    )

    GR_PATTERN = re.compile(
        r"शासन\s+निर्णय\s+क्रमांक[:ः]?\s*(.+)"
    )

    DATE_PATTERN = re.compile(
        r"दिनांक\s*[:ः]?\s*(.+)"
    )


    def extract(self, structured_document):

        metadata = GRMetadata()

        header = structured_document.sections[0].content

        lines = [
            line.strip()
            for line in header.split("\n")
            if line.strip()
        ]

        #
        # TITLE
        #

        metadata.title = lines[0]

        #
        # DEPARTMENT
        #

        for line in lines:

            match = self.DEPARTMENT_PATTERN.search(line)

            if match:

                metadata.department = match.group(1)

                break

        #
        # GR NUMBER
        #

        match = self.GR_PATTERN.search(header)

        if match:

            metadata.gr_number = match.group(1).strip()

        #
        # DATE
        #

        match = self.DATE_PATTERN.search(header)

        if match:

            metadata.issue_date = match.group(1).strip()

        return metadata