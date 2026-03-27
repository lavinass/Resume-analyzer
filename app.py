import streamlit as st
import PyPDF2

skills = ["python", "java", "sql", "machine learning", "data science", "html", "css"]

st.title("AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload Resume", type="pdf")

def extract_text(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

def analyze_resume(text):
    text = text.lower()
    found_skills = []

    for skill in skills:
        if skill in text:
            found_skills.append(skill)

    missing_skills = list(set(skills) - set(found_skills))

    return found_skills, missing_skills

if uploaded_file:
    text = extract_text(uploaded_file)

    st.subheader("Resume Content:")
    st.write(text)

    found, missing = analyze_resume(text)

    st.subheader("Skills Found:")
    st.write(found)

    st.subheader("Skills Missing:")
    st.write(missing)

    score = (len(found) / len(skills)) * 100

    st.subheader("Resume Score:")
    st.write(f"{score:.2f}%")

    if score < 50:
        st.warning("Add more skills to improve your resume!")
    elif score < 80:
        st.info("Good resume, but can improve!")
    else:
        st.success("Excellent resume!")
