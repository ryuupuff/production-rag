import fitz

def load_pdf(path):
    doc = fitz.open(path)

    full_text = ""

    for page_num, page in enumerate(doc):
        text = page.get_text()

        full_text += f"\n--- PAGE {page_num + 1} ---\n"
        full_text += text

    return full_text