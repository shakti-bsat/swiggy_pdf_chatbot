**📊 Swiggy Annual Report RAG Assistant**
An AI-powered chatbot that answers questions about the Swiggy Annual Report using Retrieval-Augmented Generation (RAG).
Built with LangChain, ChromaDB, Hugging Face embeddings, and Groq LLMs, this project demonstrates how to combine document retrieval with large language models for accurate, context-aware responses.

🚀 **Features**
Load and process PDF documents (Swiggy Annual Report).

Split text into manageable chunks for efficient retrieval.

Generate embeddings using Hugging Face (sentence-transformers/all-MiniLM-L6-v2).

Store and query embeddings with ChromaDB.

Use Groq LLMs (LLaMA 3.1) for natural language answers.

**Two interfaces:**

Streamlit app (app.py) → Web UI chatbot.

Console app (main.py) → Command-line chatbot.

**🛠️ Tech Stack**
Python 3.11+ (recommended for LangChain compatibility)

LangChain (document loaders, text splitters, retrievers)

ChromaDB (vector database)

Hugging Face embeddings

Groq API (LLM inference)

Streamlit (web interface)



**Project Structure**


SWIGGY_CHAT/
│
├── app.py              # Streamlit UI chatbot
├── main.py             # Console chatbot
├── load.py             # PDF loading
├── chunk.py            # Document splitting
├── embeddings.py       # HuggingFace embeddings
├── vec_db.py           # Chroma vector DB setup
├── retriever.py        # Retriever creation
├── rag_query.py        # Answer generation
├── llm.py              # Groq client setup
├── requirements.txt    # Dependencies
├── .env                # Environment variables (Groq API key)
└── data/
    └── swiggy_annual_report.pdf
