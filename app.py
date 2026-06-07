from pypdf import PdfReader
reader = PdfReader("Data/FDS 1.pdf")
print("Number of pageds:",len(reader.pages))