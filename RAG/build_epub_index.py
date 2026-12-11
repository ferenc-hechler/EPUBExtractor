import os
import json
import sys
import requests

import dotenv
dotenv.load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "512"))

INPUT_FOLDER = os.getenv("INPUT_FOLDER", "../output/EPUBs")


print(f"OLLAMA_URL: {OLLAMA_URL}")
print(f"EMBED_MODEL: {EMBED_MODEL}")
print(f"CHUNK_SIZE: {CHUNK_SIZE}")

print(f"INPUT_FOLDER: {INPUT_FOLDER}")


def embed(text):
    try:
        resp = requests.post(f"{OLLAMA_URL}/api/embeddings",
                             json={"model": EMBED_MODEL, "prompt": text})
        resp.raise_for_status()
        return resp.json()["embedding"]
    except requests.exceptions.ConnectionError:
        print("Couldn't reach Ollama. Is it running? Check port 11434.")
        sys.exit(1)


def determine_endl(text):
    if "\r\n" in text:
        return "\r\n"
    elif "\r" in text:
        return "\r"
    else:
        return "\n"
        
        
def load_chunks(folder):
    chunks = []
    overlap = int(0.1*CHUNK_SIZE+1)  # 10% overlap
    min_chunk_size = int(0.5*CHUNK_SIZE+1)  # 50% min chunk size
    for name in os.listdir(folder):
        if name.endswith(".txt"):
            print(f"Loading {name}...")
            with open(os.path.join(folder, name), "r", encoding="utf-8") as f:
                text = f.read()
            endl = determine_endl(text)
            current_position = 0
            while current_position < len(text):
                max_position = min(current_position + CHUNK_SIZE, len(text))
                next_position = text.rfind(f"{endl}{endl}", current_position+min_chunk_size, max_position)
                if next_position == -1:
                    next_position = text.rfind(endl, current_position+min_chunk_size, max_position)
                if next_position == -1:
                    next_position = max_position
                next_with_overlap = min(next_position + overlap, len(text))
                paragraph = text[current_position:next_with_overlap].strip()
                if paragraph:
                    chunks.append({"source": name, "startChar": current_position, "endChar": next_with_overlap, "text": paragraph})
                if next_with_overlap == len(text):
                    next_position = next_with_overlap
                current_position = next_position
    return chunks

def main():
    if len(sys.argv) > 1:
        input_folder = sys.argv[1]
    else:
        input_folder = INPUT_FOLDER
    chunks = load_chunks(INPUT_FOLDER)
    print(f"Found {len(chunks)} chunks. Embedding them now...")
    cnt = 0
    for chunk in chunks:
        text = chunk.pop("text")
        chunk["embedding"] = embed(text)
        cnt += 1
        if cnt % 100 == 0:
            print(f"Embedded {cnt} chunks...")
    print(f"Saving index.json...")
    index = json.dumps(chunks)
    index = index.replace("]},", "]},\n")
    with open("index.json", "w", encoding="utf-8") as f:
        f.write(index)
    print(f"Done. Saved index.json.")

if __name__ == "__main__":
    main()
