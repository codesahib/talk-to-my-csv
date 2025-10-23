
# Talk to my CSV

A Streamlit app that lets you upload a CSV file and **chat** with your data using LLMs + embeddings.  
It demonstrates retrieval-augmented generation (RAG) for tabular data.

---

## Features
- Upload a CSV and preview the data.
- Embed rows using HuggingFace embeddings.
- Query your data in natural language.
- Answers grounded in your CSV, not hallucinated.

---

## Tech Stack
- **Streamlit** for UI
- **ChromaDB** for vector storage
- **HuggingFace** for embeddings
- **LangChain** for orchestration

---

## Serve a local model

1. Install Ollama

Download and install Ollama from https://ollama.com. Follow instructions for your OS.

2. Serve a local model

Ollama allows you to run models locally. For example, to serve LLaMA 2(used in the project):

```bash
ollama pull llama2        # Download the LLaMA 2 model
ollama serve              # Start the Ollama server locally
```

Note: By default, Ollama serves at http://127.0.0.1:11434.

3. Verify the server is running

```bash
curl http://127.0.0.1:11434/v1/models
```

## Setup

```bash
git clone https://github.com/codesahib/talk-to-my-csv.git
cd talk-to-my-csv
pip install -r requirements.txt
streamlit run app.py
```
