import faiss
from sentence_transformers import SentenceTransformer
import numpy as np
import json

# === 1. Load saved summaries ===
with open("capria_summaries.json", "r", encoding="utf-8") as f:
    all_summaries = json.load(f)

# === 2. Load embedding model ===
model = SentenceTransformer("all-MiniLM-L6-v2")

# === 3. Prepare chunks ===
texts = [entry["summary"] + " " + entry["ocr"] for entry in all_summaries]

# === 4. Generate embeddings ===
embeddings = model.encode(texts).astype("float32")

# === 5. Create FAISS index ===
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

# === 6. Save index and metadata ===
faiss.write_index(index, "capria_index.faiss")
print("✅ FAISS index saved to capria_index.faiss")
