"""Build the search index: read the F1 documents, embed them, save them for retrieval.

Run:  .venv/bin/python index.py
"""

import json
from pathlib import Path

import faiss
from sentence_transformers import SentenceTransformer

ROOT = Path(__file__).resolve().parent
DOCS_PATH = ROOT / "data" / "f1_docs.jsonl"
INDEX_DIR = ROOT / "index"
MODEL_NAME = "intfloat/multilingual-e5-small"
DOC_PREFIX = "passage: "

# 1. Load the documents: one JSON object per line, with "id", "text" and "metadata".
with DOCS_PATH.open(encoding="utf-8") as f:
    docs = [json.loads(line) for line in f]

# 2. Embed each text: the model turns it into a vector that captures its meaning.
#    Normalizing gives every vector length 1, so inner product = cosine similarity.
#    e5 models expect a prefix on every text: "passage: " on documents here, and
#    "query: " on questions when we search. It is only for embedding, not saved.
model = SentenceTransformer(MODEL_NAME)
vectors = model.encode(
    [DOC_PREFIX + doc["text"] for doc in docs],
    batch_size=16,  # small batches keep memory use low
    normalize_embeddings=True,
    convert_to_numpy=True,
).astype("float32")  # FAISS expects float32

# 3. Put the vectors in a FAISS index. "Flat" means exact search: a query is
#    compared with every vector. "IP" means inner product.
index = faiss.IndexFlatIP(vectors.shape[1])
index.add(vectors)

# 4. Save both parts. FAISS stores only vectors, so we save the documents in the
#    same order: position i in the index is line i (from 0) in docs.jsonl.
INDEX_DIR.mkdir(exist_ok=True)
faiss.write_index(index, str(INDEX_DIR / "f1.faiss"))
with (INDEX_DIR / "docs.jsonl").open("w", encoding="utf-8") as f:
    for doc in docs:
        f.write(json.dumps(doc, ensure_ascii=False) + "\n")

print(f"Indexed {index.ntotal} vectors of dimension {index.d}")
