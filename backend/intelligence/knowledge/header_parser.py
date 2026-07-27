from backend.intelligence.knowledge.models import HeaderBlock


class HeaderParser:
<<<<<<< HEAD
    """
    Parses the HEADER section into structured components.
    """

    def parse(self, header_text: str) -> HeaderBlock:

        block = HeaderBlock()
=======

    def parse(self, header_text: str):
>>>>>>> origin/main

        lines = [
            line.strip()
            for line in header_text.split("\n")
            if line.strip()
        ]

<<<<<<< HEAD
=======
        block = HeaderBlock(
            title_lines=[],
            address_lines=[]
        )

>>>>>>> origin/main
        before_government = True

        for line in lines:

<<<<<<< HEAD
            # ----------------------------
            # Government Line
            # ----------------------------

            if "महाराष्ट्र शासन" in line:

=======
            # Government line
            if "महाराष्ट्र शासन" in line:
>>>>>>> origin/main
                block.government_line = line
                before_government = False
                continue

<<<<<<< HEAD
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
            if before_government:
                block.title_lines.append(line)
                continue

            # Department
            if "भाग" in line:          # catches विभाग / सवभाग
                block.department_line = line
                continue

            # GR number
            if "क्रमांक" in line:
                block.gr_number_line = line
                continue

            # Date
            if "नांक" in line:
                block.date_line = line
                continue

            block.address_lines.append(line)

        return block
    
>>>>>>> origin/main
