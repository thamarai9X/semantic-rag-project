# ask.py - the full RAG loop: question -> top-k chunks -> Groq answer
from config import STORE_DIR, TOP_K
from vector_store import load_store
from retriever import retrieve
from generator import generate_answer


def main():
    chunks, vectors = load_store(STORE_DIR)
    print(f"Loaded {len(chunks)} chunks. Type 'exit' to quit.\n")
    while True:
        query = input("You: ").strip()
        if query.lower() in ("exit", "quit"):
            break
        if not query:
            continue
        results = retrieve(query, chunks, vectors, TOP_K)
        print(f"\nTop {TOP_K} chunks:")
        for r in results:
            print(f"  {r['score']:.3f} | {r['source']} | {r['text'][:60]}...")
        answer = generate_answer(query, results)
        print(f"\nBot: {answer}\n")


if __name__ == "__main__":
    main()