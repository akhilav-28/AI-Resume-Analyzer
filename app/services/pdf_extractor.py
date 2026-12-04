import pymupdf


def extract_text_from_pdf(pdf_path: str) -> str:
    extracted_text = ""

    try:
        with pymupdf.open(pdf_path) as document:
            for page in document:
                extracted_text += page.get_text()

        return extracted_text

    except Exception as error:
        raise ValueError(f"PDF extraction failed: {error}")
