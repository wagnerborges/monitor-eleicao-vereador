import pdfplumber
import re

with pdfplumber.open(r"c:\projetos\monitor-eleicao-vereador\619_PI_TERESINA_2024_T1.pdf") as pdf:
    total_pages = len(pdf.pages)

    # Get pages 57-72 which should have vereador results (Anexo IX)
    for i in range(56, 72):
        page = pdf.pages[i]
        text = page.extract_text()
        if text:
            print(f"\n=== PAGE {i+1} ===")
            print(text[:5000])
