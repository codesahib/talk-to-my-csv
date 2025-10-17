
# Talk to my CSV

A Streamlit app that lets you upload a CSV file and **chat** with your data using LLMs + embeddings.  
It demonstrates retrieval-augmented generation (RAG) for tabular data.

---

## Features
- Upload a CSV and preview the data.
- Embed rows using OpenAI or Hugging Face embeddings.
- Query your data in natural language.
- Answers grounded in your CSV, not hallucinated.

---

## Tech Stack
- **Streamlit** for UI
- **ChromaDB** for vector storage
- **OpenAI / HuggingFace** for embeddings
- **LangChain** for orchestration

---

## Setup

```bash
git clone https://github.com/codesahib/talk-to-my-csv.git
cd talk-to-my-csv
pip install -r requirements.txt
streamlit run app.py
```

---

## Example Query
Upload a sales CSV and ask:
> "Which region had the lowest average sales last quarter?"

