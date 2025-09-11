import google.generativeai as genai

genai.configure(api_key="XXX")

model = genai.GenerativeModel("gemini-1.5-flash")

response = model.generate_content("Give me a fun fact about our planet.")

print(response.text)
