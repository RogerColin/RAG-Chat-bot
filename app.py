from pypdf import PdfReader
reader = PdfReader("Data/FDS 1.pdf")
first_page = reader.pages[0]
text = first_page.extract_text()
print(text)