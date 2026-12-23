# Semantic RAG Project

## Project Overview

This project is a Semantic Retrieval-Augmented Generation (RAG)
application developed using Python.

The application answers user questions using information retrieved
from documents.

## Technologies Used

- Python
- FastEmbed
- Groq LLM
- NumPy
- VS Code
- Git and GitHub

## Project Workflow

1. Data Ingestion - Read documents from the DATA folder.
2. Chunking - Split documents into smaller text chunks.
3. Embedding - Convert text chunks into numerical vectors.
4. Vector Storage - Store document chunks and embeddings.
5. Semantic Retrieval - Find relevant information using similarity search.
6. Answer Generation - Generate answers using Groq.

## Dataset

The project uses two sample documents:

- lakeside_customer_guide.txt
- lakeside_staff_handbook.txt

These documents describe a fictional bike rental company.

## Project Results

- Documents processed: 2
- Text chunks generated: 8
- Embedding dimensions: 384
- Semantic search implemented successfully.

## Example

**Question:**

How many days of paid leave do full-time staff get?

**Answer:**

Full-time staff receive 18 days of paid leave per year.

**Source:**

lakeside_staff_handbook.txt

## Running the Project

Install the required Python dependencies.

Create a `.env` file containing your Groq API key.

Build the vector index:

```powershell
python build_index.py
```

Start the question-answering application:

```powershell
python ask.py
```

## Security

API keys are stored in `.env` and excluded from GitHub.

## Conclusion

This project demonstrates how semantic search and a large language
model can work together to answer questions from documents.
