<<<<<<< HEAD
from pathlib import Path

from backend.intelligence.parser import ParserFactory

parser = ParserFactory.create("pdf")

document = parser.parse(Path( "backend/data/1%20-%20Regarding%20providing%20procedures%20to%20bring%20more%20transparency%20in%20the%20recruitment%20process%20of%20teachers%20in%20non-agricultural%20schools.pdf"
)
)

print(f"Filename    : {document.filename}")
print(f"Pages       : {document.total_pages}")

print("\nMetadata")
print(document.metadata)

print("\nFirst 500 characters:\n")
print(document.pages[0].text[:500])
=======
from backend.intelligence.parser.pdf_parser import PDFParser

parser = PDFParser()

doc = parser.parse("sample.pdf")

print("=" * 60)
print(f"ID         : {doc.id}")
print(f"Filename   : {doc.filename}")
print(f"Pages      : {doc.page_count}")
print(f"Language   : {doc.language}")
print("=" * 60)

for page in doc.pages:
    print(f"\nPage {page.number}")
    print("-" * 50) 
    print(page.text[:400])
>>>>>>> origin/main
