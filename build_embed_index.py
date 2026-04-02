#!/usr/bin/env python3
"""Build embedding index for all markdown files in workspace."""
import os
import json
import glob
import math
from urllib import request

USE_PROVIDER = "deepseek"  # "minimax" or "deepseek"
DEEPSEEK_API_KEY = os.environ.get("DEEPSEEK_API_KEY", "")
MINIMAX_API_KEY = os.environ.get("MINIMAX_API_KEY", "")
MINIMAX_GROUP_ID = os.environ.get("MINIMAX_GROUP_ID", "")
INDEX_FILE = r"C:\Users\Administrator\.openclaw\workspace\embed_index.json"
WORKSPACE = r"C:\Users\Administrator\.openclaw\workspace"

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

def build_index():
    doc_paths = glob.glob(os.path.join(WORKSPACE, "**/*.md"), recursive=True)
    doc_paths = [p for p in doc_paths if "node_modules" not in p and ".git" not in p]
    print(f"Found {len(doc_paths)} markdown files")
    
    index = {}
    batch_size = 10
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
            try:
                embs = embed_texts(texts)
                for p, emb, text in zip(valid_paths, embs, texts):
                    index[p] = {"embedding": emb, "preview": text[:200]}
                print(f"Batch {i//batch_size + 1}: indexed {len(valid_paths)} files")
            except Exception as e:
                print(f"Batch error: {e}")
                break
    
    with open(INDEX_FILE, "w") as f:
        json.dump(index, f)
    print(f"\nDone! Indexed {len(index)} files -> {INDEX_FILE}")

if __name__ == "__main__":
    build_index()
