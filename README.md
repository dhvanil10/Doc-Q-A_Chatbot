  📊 Capria RAG (Retrieval-Augmented Generation)

This project implements a complete Retrieval-Augmented Generation (RAG) pipeline using the   Capria Annual Report 2024  . It allows you to ask natural language questions about the report and get grounded answers using   GPT-4o-mini  ,   FAISS  , and   TF-IDF reranking  .

---

   🗂️ Project Structure

 Capriarag-info                               Onepager explaination   

CAPRIA_RAG/
├── data/
│   └── Capria Annual Report 2024.pdf         Input PDF
│
├── outputs/                                  Optional folder for exports
│
├── src/
│   ├── config.py                             Loads API key from .env
│   ├── extract_images.py                     PDF to image converter
│   ├── ocr.py                                GPT-4o OCR extractor
│   ├── summarize.py                          GPT-4o slide summarizer
│
├── capria_summaries.json                     Output: slide-wise OCR + summaries
├── capria_index.faiss                        Output: FAISS vector index
│
├── main.py                                   Step 1: Extract + summarize with GPT
├── embed.py                                  Step 2: Create embeddings and index
├── query.py                                  Step 3: Ask questions (CLI)
│
| 
├── .env                                      Your OpenAI API key (do not share)
├── requirements.txt                          List of required libraries
└── README.md                                 You're here
   

---

   🛠️ Setup Instructions

    1. 📥 Install Dependencies

 
pip install -r requirements.txt
   

> Make sure you’re using Python 3.8 or above.

---

    2. 🔐 Add OpenAI API Key

Create a  .env  file in the root directory:

   
OPENAI_API_KEY=sk-...
HF_TOKEN="hugging Face Token"

---

   🚀 Run the Full Pipeline (Step-by-Step)

    ✅ Step 1: Run  main.py  to extract OCR and generate summaries

 
python main.py
   

- This will:
  - Convert PDF to images
  - Use GPT-4o-mini   to extract raw text from each page (OCR)
  - Generate bullet-point summaries
- Output is saved to  capria_summaries.json 

---

   ✅ Step 2: Run  embed.py  to create vector embeddings and FAISS index

 
python embed.py
   

- This will:
  - Load summaries from JSON
  - Generate embeddings using  all-MiniLM-L6-v2 
  - Create and save a FAISS index to  capria_index.faiss 

---

    ✅ Step 3: Run  query.py  to ask natural language questions

 
python query.py
   

- Type your questions interactively in the terminal:
   text
Question: How many lives were impacted by efforts in India in 2024?
   

- The script:
  - Finds the most relevant chunks using FAISS
  - Reranks them using TF-IDF
  - Sends top content to GPT-4o-mini to answer

---

   💡 Features

- ⚡ Fast and modular — each step is cached and can be run independently
- 🧠 High-quality summarization and answers using GPT-4o-mini
- 🔍 Hybrid retrieval (dense FAISS + TF-IDF reranking)
- 🧾 Clean CLI interface — easy to extend into a chatbot or web app

---

   📦 Tech Stack

- [OpenAI GPT-4o-mini](https://platform.openai.com/)
- [Sentence Transformers](https://www.sbert.net/)
- [FAISS](https://github.com/facebookresearch/faiss)
- [Scikit-learn TF-IDF](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html)
- [PyMuPDF](https://pymupdf.readthedocs.io/en/latest/)

---
  
Powered by Capria Ventures 2024 Annual Report

