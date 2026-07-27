<<<<<<< HEAD
from backend.intelligence.knowledge.models import HeaderBlock


class HeaderParser:
    """
    Parses the HEADER section into structured components.
    """

    def parse(self, header_text: str) -> HeaderBlock:

        block = HeaderBlock()

        lines = [
            line.strip()
            for line in header_text.split("\n")
            if line.strip()
        ]

        before_government = True

        for line in lines:

            # ----------------------------
            # Government Line
            # ----------------------------

            if "महाराष्ट्र शासन" in line:

                block.government_line = line
                before_government = False
                continue

            # ----------------------------
            # Title
            # ----------------------------

            if before_government:

                block.title_lines.append(line)
                continue

            # ----------------------------
            # Department
            # ----------------------------

            if "भाग" in line:

                block.department_line = line
                continue

            # ----------------------------
            # GR Number
            # ----------------------------

            if "क्रमांक" in line:

                block.gr_number_line = line
                continue

            # ----------------------------
            # Date
            # ----------------------------

            if "नांक" in line:

                block.date_line = line
                continue

            # ----------------------------
            # Address
            # ----------------------------

            block.address_lines.append(line)

        return block
        
=======
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class HeaderBlock:
    title_lines: List[str]
    government_line: Optional[str] = None
    department_line: Optional[str] = None
    gr_number_line: Optional[str] = None
    address_lines: List[str] = None
    date_line: Optional[str] = None
>>>>>>> origin/main
