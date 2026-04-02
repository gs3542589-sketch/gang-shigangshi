#!/usr/bin/env python3
"""
Simple semantic search using DeepSeek's embedding API.
Works without local GPU/models - purely API-based.
"""
import os
import json
import math
from urllib import request

# --- Config ---
DEEPSEEK_API_KEY = os.environ.get("DEEPSEEK_API_KEY", "")
DEEPSEEK_BASE_URL = "https://api.deepseek.com"
MODEL = "deepseek-embedder"  # DeepSeek's embedding model
INDEX_FILE = r"C:\Users\Administrator\.openclaw\workspace\qmd_index.json"
TOP_K = 5

def cosine_sim(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(x * x for x in b))
    return dot / (norm_a * norm_b + 1e-8)

def embed_texts(texts, api_key):
    """Call DeepSeek embedding API."""
    url = f"{DEEPSEEK_BASE_URL}/embeddings"
    data = json.dumps({"model": MODEL, "input": texts}).encode()
    req = request.Request(url, data=data, headers={
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    })
    with request.urlopen(req, timeout=30) as resp:
        result = json.loads(resp.read())
    return [item["embedding"] for item in result["data"]]

def load_index(path):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return {}

def save_index(path, index):
    with open(path, "w") as f:
        json.dump(index, f)

def search(query, index, api_key, top_k=5):
    """Search the index for TOP_K most similar documents."""
    query_embedding = embed_texts([query], api_key)[0]
    results = []
    for path, data in index.items():
        score = cosine_sim(query_embedding, data["embedding"])
        results.append((score, path, data.get("preview", "")))
    results.sort(reverse=True)
    return results[:top_k]

def build_index(doc_paths, api_key, batch_size=10):
    """Build index for all markdown files."""
    index = {}
    for i in range(0, len(doc_paths), batch_size):
        batch = doc_paths[i:i+batch_size]
        texts = []
        valid_paths = []
        for p in batch:
            try:
                with open(p, encoding="utf-8") as f:
                    text = f.read()[:2000]  # Truncate long files
                texts.append(text)
                valid_paths.append(p)
            except Exception:
                pass
        if texts:
            embeddings = embed_texts(texts, api_key)
            for p, emb, text in zip(valid_paths, embeddings, texts):
                index[p] = {"embedding": emb, "preview": text[:200]}
            print(f"Indexed {len(valid_paths)}/{len(batch)} files...")
    return index

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python deepseek_search.py <query>")
        sys.exit(1)
    
    query = " ".join(sys.argv[1:])
    
    if not DEEPSEEK_API_KEY:
        print("Error: DEEPSEEK_API_KEY not set")
        sys.exit(1)
    
    index = load_index(INDEX_FILE)
    if not index:
        print("Index empty, need to build first: python deepseek_search.py --build")
        sys.exit(1)
    
    results = search(query, index, DEEPSEEK_API_KEY, TOP_K)
    print(f"\nSearch: {query}\n")
    for score, path, preview in results:
        print(f"[{score:.3f}] {path}")
        print(f"  {preview[:100]}...")
        print()
