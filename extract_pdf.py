import pdfplumber

with pdfplumber.open(r"c:\projetos\monitor-eleicao-vereador\619_PI_TERESINA_2024_T1.pdf") as pdf:
    print(f"Total pages: {len(pdf.pages)}")
    for i, page in enumerate(pdf.pages[:5]):
        print(f"\n=== PAGE {i+1} ===")
        text = page.extract_text()
        if text:
            print(text[:3000])
        else:
            print("No text extracted")
