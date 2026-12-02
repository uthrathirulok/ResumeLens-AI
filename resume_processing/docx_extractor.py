from docx import Document
from io import BytesIO


def extract_text_from_docx(uploaded_file):
    """
    Extract text from an uploaded DOCX resume.
    """

    try:
        document = Document(
            BytesIO(uploaded_file.getvalue())
        )

        extracted_text = []

        # Extract paragraphs
        for paragraph in document.paragraphs:
            text = paragraph.text.strip()

            if text:
                extracted_text.append(text)

        # Extract tables
        for table in document.tables:
            for row in table.rows:

                row_text = [
                    cell.text.strip()
                    for cell in row.cells
                ]

                if any(row_text):
                    extracted_text.append(
                        " | ".join(row_text)
                    )

        return "\n".join(extracted_text)

    except Exception as error:
        raise ValueError(
            f"Unable to read DOCX: {error}"
        ) from error