from resume_processing.pdf_extractor import (
    extract_text_from_pdf
)

from resume_processing.docx_extractor import (
    extract_text_from_docx
)


def extract_resume_text(uploaded_file):

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".pdf"):
        return extract_text_from_pdf(uploaded_file)

    elif file_name.endswith(".docx"):
        return extract_text_from_docx(uploaded_file)

    else:
        raise ValueError(
            "Unsupported file format. "
            "Please upload a PDF or DOCX file."
        )