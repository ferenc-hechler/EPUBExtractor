import os
import sys
import json
import math
import requests

import dotenv
dotenv.load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")
CHAT_MODEL = os.getenv("CHAT_MODEL", "qwen3.6:latest")

print(f"OLLAMA_URL: {OLLAMA_URL}")
print(f"EMBED_MODEL: {EMBED_MODEL}")
print(f"CHAT_MODEL: {CHAT_MODEL}")


def embed(text):
    try:
        resp = requests.post(f"{OLLAMA_URL}/api/embeddings",
                             json={"model": EMBED_MODEL, "prompt": text})
        resp.raise_for_status()
        return resp.json()["embedding"]
    except requests.exceptions.ConnectionError:
        print("Couldn't reach Ollama. Is it running? Check port 11434.")
        sys.exit(1)

def similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    size_a = math.sqrt(sum(x * x for x in a))
    size_b = math.sqrt(sum(y * y for y in b))
    if size_a == 0 or size_b == 0:
        return 0
    return dot / (size_a * size_b)

def load_index(path="index.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def retrieve(question, index, top_k=3):
    question_embedding = embed(question)
    scored = []
    for chunk in index:
        score = similarity(question_embedding, chunk["embedding"])
        scored.append((score, chunk))
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [chunk for score, chunk in scored[:top_k]]

def build_prompt(question, chunks):
    context = "\n\n".join(f"[From {c['source']}]\n{c['text']}" for c in chunks)
    return f"""You are a helpful assistant. Answer the question using ONLY the context below.
If the answer is not in the context, say "I don't know based on the documents I have."
Do not use outside knowledge and do not make anything up.

CONTEXT:
{context}

QUESTION:
{question}
"""

def generate(prompt):
    try:
        print(f"---\n{prompt}\n---")
        resp = requests.post(f"{OLLAMA_URL}/api/generate",
                             json={"model": CHAT_MODEL, "prompt": prompt, "stream": False})
        resp.raise_for_status()
        return resp.json()["response"]
    except requests.exceptions.ConnectionError:
        print("Couldn't reach Ollama. Is it running? Check port 11434.")
        sys.exit(1)

def main():
    if len(sys.argv) < 2:
        print('Usage: python ask.py "<your question>"')
        # sys.exit(1)
        sys.argv.append("What is the cost of the Pro plan?")
    question = sys.argv[1]
    index = load_index()
    chunks = retrieve(question, index)
    answer = generate(build_prompt(question, chunks))
    print(answer)

if __name__ == "__main__":
    main()
