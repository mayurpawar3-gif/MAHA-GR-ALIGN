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

parser = PDFParser()

raw_doc = parser.parse("sample.pdf")

clean_doc = CleanDocument(
    document=raw_doc,
    pages=raw_doc.pages.copy(),
    cleaning_steps=[]
)

pipeline = PreprocessingPipeline()

pipeline.add(WhitespaceCleaner())
pipeline.add(UnicodeNormalizer())

result = pipeline.run(clean_doc)

print(result.cleaning_steps)

print("=" * 50)

print(result.full_text[:1200])