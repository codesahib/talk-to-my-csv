
import streamlit as st
import pandas as pd
from src.embedder import create_embeddings
from src.retriever import get_answer
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Talk to my CSV")

st.title("Talk to my CSV")
st.write("Upload a CSV and ask questions about your data using LLMs + embeddings.")

uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.dataframe(df.head())
    st.success("CSV loaded successfully!")

    query = st.text_input("Ask a question about your data:")
    if query:
        with st.spinner("Thinking..."):
            answer = get_answer(df, query)
            st.write("### Answer:")
            st.write(answer)
