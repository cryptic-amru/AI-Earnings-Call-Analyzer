import fitz


def read_pdf(file_path):
    """
    Reads an earnings transcript PDF and returns
    all extracted text as a single string.
    """

    try:
        doc = fitz.open(file_path)

        transcript = ""

        for page in doc:
            transcript += page.get_text() + "\n\n"

        doc.close()

        return transcript

    except Exception as e:
        print(f"Error reading PDF: {e}")
        return None
