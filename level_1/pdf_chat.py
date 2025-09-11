import streamlit as st
from pypdf import PdfReader
import google.generativeai as genai

genai.configure(api_key="XXX")
model = genai.GenerativeModel("gemini-1.5-flash")

st.title("PDF Summarizer Chat")

uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

if uploaded_file is not None:
    reader = PdfReader(uploaded_file)
    
    all_text = ""
    for page in reader.pages:
        text = page.extract_text()
        if text:
            all_text += text + "\n"

    st.write("**PDF loaded! Generating summary...**")
    
    prompt = f"""Summarize the following document and list the important points in bullet form:{all_text}"""
    
    response = model.generate_content(prompt)
    
    st.write("### Summary & Important Points:")
    st.write(response.text)
