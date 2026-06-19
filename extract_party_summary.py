import pdfplumber
import re

with pdfplumber.open(r"c:\projetos\monitor-eleicao-vereador\619_PI_TERESINA_2024_T1.pdf") as pdf:
    # Look for party summary - Anexo VI or similar
    for i in range(40, 60):
        page = pdf.pages[i]
        text = page.extract_text()
        if text:
            print(f"\n=== PAGE {i+1} ===")
            print(text[:4000])
