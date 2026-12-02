import streamlit as st
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from resume_processing.resume_parser import (
    extract_resume_text
)


# PAGE CONFIGURATION

st.set_page_config(
    page_title="ResumeLens AI",
    page_icon="📄",
    layout="wide"
)


# APPLICATION HEADER

st.title("📄 ResumeLens AI")

st.subheader(
    "Your Intelligent Career & Talent Platform"
)

st.write(
    "Upload your resume and let ResumeLens AI "
    "extract and organize your professional information."
)

st.divider()


# SIDEBAR

st.sidebar.title("ResumeLens AI")

st.sidebar.info(
    "Phase 1: Resume Document Intelligence"
)

st.sidebar.write("Current features:")

st.sidebar.write("✅ PDF resume upload")
st.sidebar.write("✅ DOCX resume upload")
st.sidebar.write("✅ Text extraction")
st.sidebar.write("✅ Document statistics")


# RESUME UPLOAD

st.header("Upload Your Resume")

uploaded_file = st.file_uploader(
    "Choose your resume",
    type=["pdf", "docx"],
    help="Upload a PDF or DOCX resume."
)


# PROCESS RESUME

if uploaded_file is not None:

    st.success(
        f"Uploaded successfully: {uploaded_file.name}"
    )

    if uploaded_file.size > 10 * 1024 * 1024:

        st.error(
            "File is too large. "
            "Please upload a file below 10 MB."
        )

    else:

        if st.button(
            "Extract Resume Information",
            type="primary"
        ):

            try:

                with st.spinner(
                    "Extracting resume content..."
                ):

                    extracted_text = extract_resume_text(
                        uploaded_file
                    )

                if not extracted_text.strip():

                    st.warning(
                        "No readable text was found. "
                        "This may be a scanned PDF."
                    )

                else:

                    st.session_state[
                        "extracted_resume_text"
                    ] = extracted_text

                    st.session_state[
                        "resume_file_name"
                    ] = uploaded_file.name

                    st.success(
                        "Resume content extracted successfully!"
                    )

            except ValueError as error:

                st.error(str(error))

            except Exception as error:

                st.error(
                    f"Something went wrong: {error}"
                )


# DISPLAY RESULTS

if st.session_state.get("extracted_resume_text"):

    extracted_text = st.session_state[
        "extracted_resume_text"
    ]

    st.divider()

    st.header("Resume Extraction Results")

    word_count = len(extracted_text.split())

    character_count = len(extracted_text)

    page_count = extracted_text.count("--- Page ")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Words", word_count)

    col2.metric("Total Characters", character_count)

    col3.metric(
        "Pages Detected",
        page_count if page_count else "N/A"
    )

    st.subheader("Extracted Resume Content")

    st.text_area(
        "Review your extracted resume text:",
        value=extracted_text,
        height=350
    )

    st.download_button(
        label="Download Extracted Text",
        data=extracted_text,
        file_name="extracted_resume.txt",
        mime="text/plain"
    )

    st.info(
        "Phase 1 extracts document text. "
        "AI-powered resume analysis will be introduced "
        "in Phase 2."
    )


# FOOTER

st.divider()

st.caption(
    "ResumeLens AI | Built with Python and Streamlit"
)