from backend.intelligence.parser.pdf_parser import PDFParser

from backend.intelligence.preprocess.pipeline import PreprocessingPipeline
from backend.intelligence.preprocess.cleaners.whitespace import WhitespaceCleaner
from backend.intelligence.preprocess.cleaners.unicode import UnicodeNormalizer

from backend.intelligence.core.models import CleanDocument

from backend.intelligence.structure.detector import StructureDetector

from backend.intelligence.knowledge.metadata import MetadataExtractor


# Parse
parser = PDFParser()
raw = parser.parse("sample.pdf")

# Preprocess
clean = CleanDocument(
    document=raw,
    pages=raw.pages.copy(),
    cleaning_steps=[]
)

pipeline = PreprocessingPipeline()
pipeline.add(WhitespaceCleaner())
pipeline.add(UnicodeNormalizer())

clean = pipeline.run(clean)

# Detect Structure
structured = StructureDetector().detect(clean)

# Extract Metadata
metadata = MetadataExtractor().extract(structured)

print("=" * 60)
print("TITLE      :", metadata.title)
print("DEPARTMENT :", metadata.department)
print("GR NUMBER  :", metadata.gr_number)
print("DATE       :", metadata.issue_date)
print("=" * 60)