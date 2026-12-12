import os
import json
import sys
import requests

import dotenv
dotenv.load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434")  # faster than localhost to avoid DNS resolution issues
EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "1024"))  # Default chunk size is 1024 characters

INPUT_FOLDER = os.getenv("INPUT_FOLDER", "../output/EPUBs/EBOOKS/_AKTUELL/LLMs_EPUB")  # "../output/EPUBs"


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
        
def chunk_text(text, name):
    chunks = []
    overlap = int(0.1*CHUNK_SIZE+1)  # 10% overlap
    min_chunk_size = int(0.5*CHUNK_SIZE+1)  # 50% min chunk size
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
            chunks.append({"source": name, "startChar": current_position, "chunk_size": next_with_overlap - current_position, "text": paragraph})
        if next_with_overlap == len(text):
            next_position = next_with_overlap
        current_position = next_position
    return chunks

def load_chunks(folder):
    chunks = []
    for name in os.listdir(folder):
        if name.endswith(".txt"):
            print(f"Loading {name}...")
            with open(os.path.join(folder, name), "r", encoding="utf-8") as f:
                text = f.read()
            chunks.extend(chunk_text(text, name))
    return chunks

def create_chunk_indexes(folder):
    for name in os.listdir(folder):
        if not name.endswith(".txt"):
            continue
        txt_path = os.path.join(folder, name)
        index_path = os.path.join(folder, name[:-4] + "-rag.json")

        stat = os.stat(txt_path)
        filesize = stat.st_size
        last_modified = stat.st_mtime

        # Keep existing index if source file is unchanged
        if os.path.exists(index_path):
            try:
                with open(index_path, "r", encoding="utf-8") as f:
                    existing_index = json.load(f)
                if (existing_index.get("filesize") == filesize
                        and existing_index.get("last_modified") == last_modified):
                    print(f"Skipping {name}: index is up to date.")
                    continue
            except (json.JSONDecodeError, OSError):
                pass  # Corrupt index, recreate it below

        print(f"Indexing {name}...")
        with open(txt_path, "r", encoding="utf-8") as f:
            text = f.read()
        chunks = chunk_text(text, name)
        print(f"Found {len(chunks)} chunks in {name}. Embedding them now...")
        cnt = 0
        for chunk in chunks:
            text = chunk.pop("text")
            chunk["embedding"] = embed(text)
            cnt += 1
            if cnt % 100 == 0:
                print(f"Embedded {cnt} chunks...")
        print(f"Saving {index_path}...")
        with open(index_path, "w", encoding="utf-8") as f:
            f.write('{"source": %s, "filesize": %d, "last_modified": %r, "chunks": [\n' % (json.dumps(name), filesize, last_modified))
            for i, chunk in enumerate(chunks):
                chunk.pop("source")
                f.write(json.dumps(chunk))
                f.write(",\n" if i < len(chunks) - 1 else "\n")
            f.write("]}\n")
        print(f"Done. Saved {index_path}.")

def main():
    if len(sys.argv) > 1:
        input_folder = sys.argv[1]
    else:
        input_folder = INPUT_FOLDER
    create_chunk_indexes(INPUT_FOLDER)

if __name__ == "__main__":
    main()