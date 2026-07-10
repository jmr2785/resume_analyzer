import pdfplumber


def extract_text_from_pdf(file_path):
    # This function opens a PDF and returns all readable text as one string.
    # If the file is not a real PDF, it returns None so app.py can show an error.
    try:
        text_parts = []

        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()

                if page_text:
                    text_parts.append(page_text)

        return "\n\n".join(text_parts)

    except Exception:
        return None
