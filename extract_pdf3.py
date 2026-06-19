import pdfplumber

with pdfplumber.open(r"c:\projetos\monitor-eleicao-vereador\619_PI_TERESINA_2024_T1.pdf") as pdf:
    # Extract pages 40-65 to find vote counts
    for i in range(39, 65):
        page = pdf.pages[i]
        text = page.extract_text()
        if text and ('votos' in text.lower() or 'voto' in text.lower()):
            # Check if it has actual numbers
            lines = text.split('\n')
            for line in lines:
                if any(c.isdigit() for c in line) and len(line) > 10:
                    print(f"PAGE {i+1}: {line}")
            print(f"=== PAGE {i+1} FULL ===")
            print(text[:3000])
            print()
