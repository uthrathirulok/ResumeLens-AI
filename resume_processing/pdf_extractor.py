import fitz


def extract_text_from_pdf(uploaded_file):
    """
    Extract text from an uploaded PDF resume.
    """

    try:
        pdf_document = fitz.open(
            stream=uploaded_file.getvalue(),
            filetype="pdf"
        )

        extracted_text = []

        for page_number, page in enumerate(
            pdf_document, start=1
        ):
            page_text = page.get_text("text")

            if page_text.strip():
                extracted_text.append(
                    f"--- Page {page_number} ---\n{page_text}"
                )

        pdf_document.close()

        return "\n\n".join(extracted_text)

    except Exception as error:
        raise ValueError(
            f"Unable to read PDF: {error}"
        ) from error