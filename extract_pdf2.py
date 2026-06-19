import pdfplumber

with pdfplumber.open(r"c:\projetos\monitor-eleicao-vereador\619_PI_TERESINA_2024_T1.pdf") as pdf:
    # Extract pages 6-20 to find prefeito results
    for i in range(5, 20):
        page = pdf.pages[i]
        print(f"\n=== PAGE {i+1} ===")
        text = page.extract_text()
        if text:
            print(text[:4000])
        else:
            print("No text extracted")
