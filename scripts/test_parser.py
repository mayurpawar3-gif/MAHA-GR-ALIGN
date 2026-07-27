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