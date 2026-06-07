from pypdf import PdfReader

reader = PdfReader("Data/FDS 1.pdf")

all_text = ""

for page in reader.pages:
    text = page.extract_text()
    all_text+=text

chunk_size = 1000
overlap = 200
step = chunk_size - overlap

chunks = []

for i in range(0,len(all_text),step):
    chunk = all_text[i:i+chunk_size]
    chunks.append(chunk)

print("Total chunks:",len(chunks))