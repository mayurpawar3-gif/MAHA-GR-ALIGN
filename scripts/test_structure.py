from backend.intelligence.parser.pdf_parser import PDFParser
from backend.intelligence.preprocess.pipeline import PreprocessingPipeline
from backend.intelligence.preprocess.cleaners.whitespace import WhitespaceCleaner
from backend.intelligence.preprocess.cleaners.unicode import UnicodeNormalizer
from backend.intelligence.core.models import CleanDocument

from backend.intelligence.structure.detector import StructureDetector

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

detector = StructureDetector()

structured = detector.detect(clean)

print("=" * 70)

for section in structured.sections:

    print(section.type)

    print(section.title)

    print("-" * 50)

    print(section.content[:300])

    print()