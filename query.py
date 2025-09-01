import faiss
import json
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from openai import OpenAI
from dotenv import load_dotenv
import os

# === Load OpenAI key ===
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# === Load summaries and index ===
with open("capria_summaries.json", "r", encoding="utf-8") as f:
    metadata = json.load(f)

index = faiss.read_index("capria_index.faiss")
model = SentenceTransformer("all-MiniLM-L6-v2")

# --- Embed the user question ---
def embed_text(text):
    return model.encode([text])[0]

# --- Re-rank using keyword overlap ---
def rerank_by_keyword_overlap(question, chunks, top_k=10):
    texts = [chunk['summary'] + " " + chunk['ocr'] for chunk in chunks]
    corpus = [question] + texts
    vectorizer = TfidfVectorizer().fit(corpus)
    vectors = vectorizer.transform(corpus)

    query_vec = vectors[0]
    chunk_vecs = vectors[1:]
    similarities = (chunk_vecs @ query_vec.T).toarray().flatten()
    reranked_indices = np.argsort(similarities)[::-1][:top_k]
    return [chunks[i] for i in reranked_indices]

# --- Main QA Function ---
def ask_question(question, k=10):
    query_vec = embed_text(question).reshape(1, -1).astype("float32")
    _, I = index.search(query_vec, k * 2)

    initial_chunks = [metadata[i] for i in I[0]]
    top_chunks = rerank_by_keyword_overlap(question, initial_chunks, top_k=k)


    context = "\n\n".join([
        f"--- Slide {c['page']} - {c['title']}\nSummary:\n{c['summary']}\nOCR:\n{c['ocr'][:500]}"
        for c in top_chunks
    ])

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": (
                "You are an expert analyst helping answer questions strictly using the document context below. "
                "Only answer if the answer is clearly present in the text; otherwise respond with 'Not found in the document'."
                "Answer using only the provided document context. If the question asks 'how' or 'why', explain the process or reasoning based on the retrieved context. Do not just state outcomes—include the method if mentioned."
            )},
            {"role": "user", "content": f"Document:\n{context}\n\nQuestion: {question}"}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content.strip()

# === CLI ===
if __name__ == "__main__":
    print("🧠 Ask a question (type 'exit' to quit):")
    while True:
        question = input("\nQuestion: ")
        if question.lower() in {"exit", "quit"}:
            break
        answer = ask_question(question)
        print(f"\n✅ Answer:\n{answer}")
        print("-" * 80)
