from backend.intelligence.parser.pdf_parser import PDFParser

from backend.intelligence.preprocess.pipeline import (
    PreprocessingPipeline
)

from backend.intelligence.preprocess.cleaners.whitespace import (
    WhitespaceCleaner
)

from backend.intelligence.preprocess.cleaners.unicode import (
    UnicodeNormalizer
)

from backend.intelligence.core.models import CleanDocument

from backend.intelligence.structure.detector import (
    StructureDetector
)

from backend.intelligence.knowledge.header_parser import (
    HeaderParser
)


parser = PDFParser()

raw = parser.parse("sample.pdf")

clean = CleanDocument(
    document=raw,
    pages=raw.pages.copy(),
    cleaning_steps=[]
)

pipeline = PreprocessingPipeline()

pipeline.add(WhitespaceCleaner())
pipeline.add(UnicodeNormalizer())

clean = pipeline.run(clean)

structured = StructureDetector().detect(clean)

header_section = structured.sections[0]

parser = HeaderParser()

header = parser.parse(header_section.content)

print("=" * 60)

print("TITLE")
print(header.title_lines)

print()

print("GOVERNMENT")
print(header.government_line)

print()

print("DEPARTMENT")
print(header.department_line)

print()

print("GR NUMBER")
print(header.gr_number_line)

print()

print("ADDRESS")
print(header.address_lines)

print()

print("DATE")
print(header.date_line)

print("=" * 60)
