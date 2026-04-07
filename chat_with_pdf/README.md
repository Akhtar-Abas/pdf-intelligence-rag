# 📄 AI-Powered PDF Chat (RAG System)

A professional-grade Retrieval-Augmented Generation (RAG) system built with **Django**, **LangChain**, and **Pinecone**. This application allows users to upload PDF documents and have real-time, context-aware conversations with the content using **Gemini 2.0 Flash** via OpenRouter.

---

## 🚀 Key Features
* **PDF Ingestion:** Automatic text extraction and chunking using `RecursiveCharacterTextSplitter`.
* **Vector Storage:** High-performance similarity search powered by **Pinecone (Serverless)**.
* **AI Model:** Integrated with **Gemini 2.0 Flash** for fast and accurate responses.
* **REST API:** Clean and documented endpoints using **Django Rest Framework (DRF)**.
* **Security:** Environment-based configuration for API keys.

---

## 🛠️ Architecture Flow
1. **Upload:** User sends a PDF via POST request.
2. **Process:** System splits text into semantic chunks (1000 chars with 100 char overlap).
3. **Embed:** Chunks are converted into 1536-dimensional vectors using `text-embedding-3-small`.
4. **Store:** Vectors are indexed in Pinecone.
5. **Query:** When a question is asked, the system retrieves the top 3 relevant chunks and sends them to Gemini for the final answer.



---

## ⚙️ Setup Instructions

### 1. Clone the repository
```bash
git clone [https://github.com/Akhtar-Abas/pdf-intelligence-rag.git](https://github.com/Akhtar-Abas/pdf-intelligence-rag.git)