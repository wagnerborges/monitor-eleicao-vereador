import pdfplumber
import re

with pdfplumber.open(r"c:\projetos\monitor-eleicao-vereador\619_PI_TERESINA_2024_T1.pdf") as pdf:
    total_pages = len(pdf.pages)

    # Find page with vereador results (Anexo IX - vereador)
    for i in range(total_pages):
        page = pdf.pages[i]
        text = page.extract_text()
        if text and 'Vereador' in text and re.search(r'\d{3,}', text) and 'Resultado' in text:
            print(f"\n=== PAGE {i+1} - VEREADOR RESULTS ===")
            print(text[:5000])
