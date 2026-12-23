# generator.py - STEP 8: Output (send question + top-k chunks to the Groq LLM)
from groq import Groq

from config import GROQ_API_KEY, GROQ_MODEL

if not GROQ_API_KEY:
    raise SystemExit("GROQ_API_KEY is missing. Put it in your .env file.")

client = Groq(api_key=GROQ_API_KEY)

SYSTEM_PROMPT = (
    "You are a helpful assistant. Answer ONLY from the context given. "
    "If the answer is not in the context, say: I don't know based on the documents. "
    "At the end, name the source files you used."
)


def build_prompt(query, results):
    context_parts = []
    for n, r in enumerate(results, start=1):
        context_parts.append(f"[{n}] (source: {r['source']})\n{r['text']}")
    context = "\n\n".join(context_parts)
    return f"Context:\n{context}\n\nQuestion: {query}\nAnswer:"


def generate_answer(query, results):
    prompt = build_prompt(query, results)
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
    )
    return response.choices[0].message.content