from pathlib import Path
from pypdf import PdfReader

DOCUMENTS_FOLDER = Path("documents")

pdf_files = list(DOCUMENTS_FOLDER.glob("*.pdf"))

if not pdf_files:
    raise FileNotFoundError("documents klasöründe PDF bulunamadı.")

for pdf_file in pdf_files:
    print(f"Okunan dosya: {pdf_file.name}")

    reader = PdfReader(pdf_file)

    text = ""
    CHUNK_SIZE = 500

    for i, page in enumerate(reader.pages):
        print(f"{i+1}. sayfa okundu.")
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    print("\nToplam karakter:", len(text))

chunks = []

for i in range(0, len(text), CHUNK_SIZE):
    chunk = text[i:i + CHUNK_SIZE]
    chunks.append(chunk)

print(f"\nToplam chunk sayısı: {len(chunks)}")

print("\nİlk chunk:\n")
print(chunks[0])