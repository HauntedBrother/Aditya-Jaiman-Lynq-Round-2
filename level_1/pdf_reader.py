from pypdf import PdfReader
import google.generativeai as genai

genai.configure(api_key="XXX")
model = genai.GenerativeModel("gemini-1.5-flash")

pdf_path = "sample.pdf"
reader = PdfReader(pdf_path)

all_text = ""
for page in reader.pages:
    text = page.extract_text()
    if text:
        all_text += text + "\n"

prompt = f"""Summarize the following document and list the important points in bullet form:{all_text}"""

response = model.generate_content(prompt)
print(response.text)
