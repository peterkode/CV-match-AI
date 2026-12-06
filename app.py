import streamlit as st
from pypdf import PdfReader
import ollama

st.title("CV Match Engine")
st.caption("Upload your CV and discover how well it matches your dream job")

uploaded_file = st.file_uploader(
    "UPLOAD YOUR RESUME",
    type=["pdf"]
)

if uploaded_file:
    st.write("✅ RESUME UPLOADED!")

    pdf = PdfReader(uploaded_file)

    cv_text = ""

    for page in pdf.pages:
        cv_text += page.extract_text() or ""
    
    job_description = st.text_area(
        "INSERT JOB DESCRIPTION",
        height = 400
    )

if st.button("Analyze Match"):

    if not job_description.strip():
        st.warning("Please enter a job description.")

    else:

        st.write("Analyzing...")

        response = ollama.chat(
            model="qwen2.5",
            messages=[
                {
                    "role": "user",
                    "content": f"""
Analyze the match between this resume and this job description.

Resume:
{cv_text}

Job Description:
{job_description}

Return ONLY:

Match Score: X/100

Strengths:
- item
- item

Missing Skills:
- item
- item

Recommendation:
Short recommendation in one sentence.

Maximum 120 words.
"""
                }
            ]
        )

        st.write(response["message"]["content"])

