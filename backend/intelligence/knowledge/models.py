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