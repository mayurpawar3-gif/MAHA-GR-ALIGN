from dataclasses import dataclass, field
from enum import Enum
from typing import List


class SectionType(Enum):

    HEADER = "header"

    REFERENCES = "references"

    PREAMBLE = "preamble"

    GOVERNMENT_DECISION = "government_decision"

    COMMITTEE_STRUCTURE = "committee_structure"

    RESPONSIBILITIES = "responsibilities"

    SIGNATURE = "signature"

    DISTRIBUTION = "distribution"

    ANNEXURE = "annexure"

    UNKNOWN = "unknown"


@dataclass
class Section:
    type: SectionType
    title: str
    content: str
    page_number: int


@dataclass
class StructuredDocument:
    document_id: str
    sections: List[Section] = field(default_factory=list)