# 🚀 AI Knowledge & Data Intelligence Platform

An end-to-end AI system combining **Data Analysis, SQL querying, and Retrieval-Augmented Generation (RAG)** into a single interactive platform.

---

# 🧠 Overview

This project allows users to:

* Upload datasets (CSV)
* Upload documents (PDF)
* Query data using SQL
* Perform data analysis
* Ask questions about documents using RAG
* Get intelligent, context-aware responses

---

# 🎯 Features

## 📊 Data Analysis

* CSV upload
* Summary statistics
* Missing value detection
* Correlation analysis

## 🗃️ SQL Query Engine

* Run SQL queries on uploaded dataset
* Supports SELECT, GROUP BY, filtering

## 📄 Document Chat (RAG)

* Upload PDF documents
* Text chunking & embeddings
* Semantic search using FAISS
* Context-based answer generation
* Source attribution

## 🤖 AI Integration

* Combines structured (data) and unstructured (documents) processing
* Uses LLM for intelligent responses

---

# 🏗️ Architecture

User Input
→ Determine query type
→
[ Data Module | SQL Module | RAG Module ]
→
LLM Response / Data Output

---

# 🛠 Tech Stack

* Python
* Pandas, NumPy
* SQLite
* FAISS
* Hugging Face Transformers
* LangChain
* Streamlit

---

# 📂 Project Structure

```bash
ai-knowledge-platform/
│── app.py
│── rag_module.py
│── data_module.py
│── sql_module.py
│── requirements.txt
│── README.md
```

---

# ▶️ Installation

```bash
pip install -r requirements.txt
```

---

# ▶️ Run

```bash
streamlit run app.py
```

---

# 💡 Example Use Cases

* Analyze dataset trends
* Run SQL queries on data
* Ask questions about PDF documents
* Generate insights automatically

---

# 🚧 Future Improvements

* Add multi-document support
* Improve query classification
* Add authentication
* Deploy online

---

# 💼 Resume Impact

This project demonstrates:

* Full-stack AI system design
* Data analysis and SQL integration
* Retrieval-Augmented Generation (RAG)
* Practical use of LLMs

---

# 👩‍💻 Author

Tejaswini 
