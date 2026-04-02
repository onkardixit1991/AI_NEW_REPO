# AI Agent with RAG (Local LLM)

This project implements a simple **AI Agent with Retrieval-Augmented Generation (RAG)** using a **local LLM server**.

The agent retrieves relevant knowledge from a vector database and sends the context to the LLM to generate accurate answers.

---

## Architecture

User → AI Agent → Retriever → Vector Database → Context → Local LLM → Response

Technologies used:

- Python
- LangChain
- FAISS (Vector Database)
- Sentence Transformers (Embeddings)
- Local LLM server (LM Studio)

---

## Project Structure

AI-Agent-RAG

├── README.md  
├── requirements.txt  
├── .env  
├── architecture.mmd  

├── data  
│   └── knowledge.txt  

└── src  
&nbsp;&nbsp;&nbsp;&nbsp;├── agent.py  
&nbsp;&nbsp;&nbsp;&nbsp;├── vector_store.py  
&nbsp;&nbsp;&nbsp;&nbsp;└── tools.py  

---

## Prerequisites

Install:

- Python 3.11
- LM Studio

Download Python:  
https://www.python.org/downloads/

Download LM Studio:  
https://lmstudio.ai/

---

## Installation

Clone or download the project.

Create virtual environment:

```bash
python -m venv venv