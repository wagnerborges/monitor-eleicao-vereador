import pdfplumber
import re

with pdfplumber.open(r"c:\projetos\monitor-eleicao-vereador\619_PI_TERESINA_2024_T1.pdf") as pdf:
    total_pages = len(pdf.pages)

    # Look for Anexo X with party totals for vereador
    for i in range(72, 108):
        page = pdf.pages[i]
        text = page.extract_text()
        if text and ('Vereador' in text or 'vereador' in text) and 'Anexo X' in text:
            print(f"\n=== PAGE {i+1} - PARTY TOTALS ===")
            print(text[:5000])
        elif text and 'Vereador' in text and re.search(r'\d{4,}', text):
            lines = text.split('\n')
            for line in lines:
                if re.search(r'\d{4,}', line):
                    print(f"P{i+1}: {line}")
