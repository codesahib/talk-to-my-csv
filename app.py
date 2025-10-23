import streamlit as st
import pandas as pd
from src.retriever import get_answer

st.title("Talk to my CSV")

uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])
if uploaded_file:
    df = pd.read_csv(uploaded_file)

    query = st.text_input("Ask a question about your data:")
    if query:
        with st.spinner("Fetching answer..."):
            answer = get_answer(df, query)
        st.success(answer)
