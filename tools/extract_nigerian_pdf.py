import pdfplumber
from pathlib import Path

pdf_path = Path(r"D:\WebSites\Security\Nigerian.pdf")
out_path = Path(r"D:\WebSites\Security\Nigerian.txt")

if not pdf_path.exists():
    print(f"PDF not found: {pdf_path}")
    raise SystemExit(1)

all_text = []
with pdfplumber.open(str(pdf_path)) as pdf:
    for i, page in enumerate(pdf.pages, start=1):
        text = page.extract_text() or ''
        # Add a simple page separator to help later parsing
        all_text.append(f"\n--- PAGE {i} ---\n")
        all_text.append(text)

out_path.write_text('\n'.join(all_text), encoding='utf-8')
print(f"Wrote extracted text to {out_path}")
