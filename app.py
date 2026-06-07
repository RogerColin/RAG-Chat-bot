from pypdf import PdfReader
reader = PdfReader("Data/FDS 1.pdf")
all_text = ""
for page in reader.pages:
    text = page.extract_text()
    all_text+=text
print(type(all_text))
print("Total Words:",len(all_text))