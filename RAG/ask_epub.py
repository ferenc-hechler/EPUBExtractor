import os
import sys
import json
import math
import requests
import numpy as np

import dotenv
dotenv.load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")
CHAT_MODEL = os.getenv("CHAT_MODEL", "qwen3.6:latest")
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "1024"))  # Default chunk size is 1024 characters

INPUT_FOLDER = os.getenv("INPUT_FOLDER", "../output/EPUBs")  # "../output/EPUBs/EBOOKS/_AKTUELL/LLMs_EPUB"
DEFAULT_QUESTION = os.getenv("DEFAULT_QUESTION", "What is the name of the ship?")

print(f"OLLAMA_URL: {OLLAMA_URL}")
print(f"EMBED_MODEL: {EMBED_MODEL}")
print(f"CHAT_MODEL: {CHAT_MODEL}")
print(f"INPUT_FOLDER: {INPUT_FOLDER}")
print(f"DEFAULT_QUESTION: {DEFAULT_QUESTION}")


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
    a, b = np.array(a), np.array(b)
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))

def similarity_manual(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    size_a = math.sqrt(sum(x * x for x in a))
    size_b = math.sqrt(sum(y * y for y in b))
    if size_a == 0 or size_b == 0:
        return 0
    return dot / (size_a * size_b)

def load_index(path="index.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def load_rag_indices(folder):
    index = []
    for name in os.listdir(folder):
        if name.endswith("-rag.json"):
            print(f"Loading {name}...")
            with open(os.path.join(folder, name), "r", encoding="utf-8") as f:
                json_data = json.load(f)
                index.append(json_data)
    return index    

def retrieve(question, indices, top_k=3):
    question_embedding = np.array(embed(question))

    # Alle Chunk-Embeddings als Matrix: Form (n_chunks, dim)
    all_embeddings = []
    all_sources = []
    all_chunks = []
    for index in indices:
        for chunk in index["chunks"]:
            all_embeddings.append(chunk["embedding"])
            all_sources.append(index["source"])
            all_chunks.append(chunk)

    if not all_embeddings:
        return []

    matrix = np.vstack(all_embeddings)          # (n_chunks, dim)

    # Cosine similarity für alle Chunks auf einmal:
    # Zeilennormen der Matrix vorberechnen
    norms = np.linalg.norm(matrix, axis=1)     # (n_chunks,)
    q_norm = np.linalg.norm(question_embedding)

    # Matrix-Vektor-Multiplikation: (n_chunks, dim) @ (dim,) -> (n_chunks,)
    scores = (matrix @ question_embedding) / (norms * q_norm)

    # Top-k über argsort
    top_idx = np.argsort(scores)[::-1][:top_k]

    return [(float(scores[i]), all_sources[i], all_chunks[i]) for i in top_idx]

def build_prompt(question, best_chunks):
    context = ""
    for score, source, chunk in best_chunks:
        text = retrieve_text_from_source(source, chunk)
        text = text.replace("`", "'")
        startChar = chunk["startChar"] 
        context += f"\n[From {source} at character {startChar}]\n\n```\n{text}\n```\n"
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

def retrieve_text_from_source(source, chunk):
    txt_path = os.path.join(INPUT_FOLDER, source)
    with open(txt_path, "r", encoding="utf-8") as f:
        text = f.read()
    start_char = chunk["startChar"]
    chunk_size = chunk["chunk_size"]
    start_char = max(0, min(start_char-(CHUNK_SIZE//2), len(text)))
    chunk_size = chunk_size + CHUNK_SIZE
    return text[start_char:start_char + chunk_size]

def show_chunks(chunks):
    for score, source, chunk in chunks:
        print(f"Score: {score:.4f}, Source: {source}, StartChar: {chunk['startChar']}, Chunk Size: {chunk['chunk_size']}")
        text = retrieve_text_from_source(source, chunk)
        print(f"Text:\n\n```\n{text}\n```")

def main():
    if len(sys.argv) < 2:
        print('Usage: python ask_epub.py "<your question>"')
        # sys.exit(1)
        sys.argv.append(DEFAULT_QUESTION)
    question = sys.argv[1]
    index = load_rag_indices(INPUT_FOLDER)
    best_chunks = retrieve(question, index)
    #show_chunks(best_chunks)
    answer = generate(build_prompt(question, best_chunks))
    print(answer)

if __name__ == "__main__":
    main()