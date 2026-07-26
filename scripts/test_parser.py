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