import pdfplumber
import re

with pdfplumber.open(r"c:\projetos\monitor-eleicao-vereador\619_PI_TERESINA_2024_T1.pdf") as pdf:
    total_pages = len(pdf.pages)
    print(f"Total: {total_pages} pages")

    # Find pages with vote data
    for i in range(total_pages):
        page = pdf.pages[i]
        text = page.extract_text()
        if text:
            # Look for pages with "Prefeito" and vote numbers
            if ('Prefeito' in text or 'PREFEITO' in text) and re.search(r'\d{4,}', text):
                print(f"\n=== PAGE {i+1} - PREFEITO DATA ===")
                print(text[:4000])
