import google.generativeai as genai

genai.configure(api_key = "Your-key")

model = genai.GenerativeModel("gemini-2.5-flash")

response = model.generate_content("What is Data Science ?")

print(response.text)