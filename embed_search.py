#!/usr/bin/env python3
"""
Semantic search using MiniMax or DeepSeek embedding API.
API key配置: set MINIMAX_API_KEY or DEEPSEEK_API_KEY environment variable
"""
import os
import json
import math
from urllib import request

# Config
USE_PROVIDER = "minimax"  # "minimax" or "deepseek"
DEEPSEEK_API_KEY = os.environ.get("DEEPSEEK_API_KEY", "")
MINIMAX_API_KEY = os.environ.get("MINIMAX_API_KEY", "")
MINIMAX_GROUP_ID = os.environ.get("MINIMAX_GROUP_ID", "")
MODEL = "deepseek-embedder" if USE_PROVIDER == "deepseek" else "embo-01"
INDEX_FILE = r"C:\Users\Administrator\.openclaw\workspace\embed_index.json"

def cosine_sim(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(x * x for x in b))
    return dot / (norm_a * norm_b + 1e-8)

def embed_texts(texts):
    if USE_PROVIDER == "deepseek":
        url = "https://api.deepseek.com/embeddings"
        data = json.dumps({"model": "deepseek-embedder", "input": texts}).encode()
        headers = {"Authorization": f"Bearer {DEEPSEEK_API_KEY}", "Content-Type": "application/json"}
    else:
        url = "https://api.minimax.io/embeddings"
        data = json.dumps({"model": "embo-01", "input": texts, "group_id": MINIMAX_GROUP_ID}).encode()
        headers = {"Authorization": f"Bearer {MINIMAX_API_KEY}", "Content-Type": "application/json"}
    
    req = request.Request(url, data=data, headers=headers)
    with request.urlopen(req, timeout=30) as resp:
        result = json.loads(resp.read())
    return [item["embedding"] for item in result["data"]]

def load_index(path):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return {}

def search_index(query, index, top_k=5):
    query_emb = embed_texts([query])[0]
    results = []
    for path, data in index.items():
        score = cosine_sim(query_emb, data["embedding"])
        results.append((score, path, data.get("preview", "")))
    results.sort(reverse=True)
    return results[:top_k]

def build_index(doc_paths, batch_size=10):
    index = {}
    for i in range(0, len(doc_paths), batch_size):
        batch = doc_paths[i:i+batch_size]
        texts, valid_paths = [], []
        for p in batch:
            try:
                with open(p, encoding="utf-8") as f:
                    text = f.read()[:2000]
                texts.append(text)
                valid_paths.append(p)
            except Exception:
                pass
        if texts:
            embs = embed_texts(texts)
            for p, emb, text in zip(valid_paths, embs, texts):
                index[p] = {"embedding": emb, "preview": text[:200]}
            print(f"Indexed {len(valid_paths)}/{len(batch)}")
    return index

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python embed_search.py <query>")
        sys.exit(1)
    query = " ".join(sys.argv[1:])
    api_key = DEEPSEEK_API_KEY if USE_PROVIDER == "deepseek" else MINIMAX_API_KEY
    if not api_key:
        print(f"Error: {USE_PROVIDER.upper()}_API_KEY not set")
        sys.exit(1)
    index = load_index(INDEX_FILE)
    if not index:
        print("Index empty. Build first.")
        sys.exit(1)
    results = search_index(query, index)
    print(f"\nSearch: {query}\n")
    for score, path, preview in results:
        print(f"[{score:.3f}] {path}")
        print(f"  {preview[:100]}...")
        print()
