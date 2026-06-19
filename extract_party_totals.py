import pdfplumber

with pdfplumber.open(r"c:\projetos\monitor-eleicao-vereador\619_PI_TERESINA_2024_T1.pdf") as pdf:
    page = pdf.pages[45]  # Page 46 (index 45)
    text = page.extract_text()
    print(text)
