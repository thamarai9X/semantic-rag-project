# ingest.py - STEP 1: Data ingestion (read every document in the data folder)
import os
from pypdf import PdfReader

def read_txt(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def read_pdf(path):
    reader = PdfReader(path)
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(pages)

def load_documents(data_dir):
    documents = []
    for file_name in sorted(os.listdir(data_dir)):
        path = os.path.join(data_dir, file_name)
        if file_name.lower().endswith((".txt", ".md")):
            text = read_txt(path)
        elif file_name.lower().endswith(".pdf"):
            text = read_pdf(path)
        else:
            continue
        documents.append({"source": file_name, "text": text})
        print(f"Loaded {file_name} ({len(text)} characters)")
    return documents