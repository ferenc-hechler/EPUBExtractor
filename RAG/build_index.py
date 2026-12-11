import os
import json
import sys
import requests

import dotenv
dotenv.load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")

print(f"OLLAMA_URL: {OLLAMA_URL}")
print(f"EMBED_MODEL: {EMBED_MODEL}")


def embed(text):
    try:
        resp = requests.post(f"{OLLAMA_URL}/api/embeddings",
                             json={"model": EMBED_MODEL, "prompt": text})
        resp.raise_for_status()
        return resp.json()["embedding"]
    except requests.exceptions.ConnectionError:
        print("Couldn't reach Ollama. Is it running? Check port 11434.")
        sys.exit(1)

def load_chunks(folder="documents"):
    chunks = []
    for name in os.listdir(folder):
        if name.endswith(".txt"):
            with open(os.path.join(folder, name), "r", encoding="utf-8") as f:
                text = f.read()
            for paragraph in text.split("\n\n"):
                paragraph = paragraph.strip()
                if paragraph:
                    chunks.append({"source": name, "text": paragraph})
    return chunks

def main():
    chunks = load_chunks()
    print(f"Found {len(chunks)} chunks. Embedding them now...")
    for chunk in chunks:
        chunk["embedding"] = embed(chunk["text"])
    with open("index.json", "w", encoding="utf-8") as f:
        json.dump(chunks, f)
    print(f"Done. Saved index.json with {len(chunks)} chunks.")

if __name__ == "__main__":
    main()
