from backend.intelligence.knowledge.models import HeaderBlock


class HeaderParser:

    def parse(self, header_text: str):

        lines = [
            line.strip()
            for line in header_text.split("\n")
            if line.strip()
        ]

        block = HeaderBlock(
            title_lines=[],
            address_lines=[]
        )

        before_government = True

        for line in lines:

            # Government line
            if "महाराष्ट्र शासन" in line:
                block.government_line = line
                before_government = False
                continue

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
    