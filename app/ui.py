"""
ui.py — Streamlit demo interface.

Run with: streamlit run app/ui.py

Features:
    - Natural language query input
    - Pipeline configuration selector (baseline / full_pipeline for demo)
    - Answer display with inline citations [DocTitle, Section X, p.N]
    - Source chunk display (expandable)
    - Response latency display
"""

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="Regulatory Intelligence RAG",
    page_icon="📋",
    layout="wide",
)

st.title("Regulatory Intelligence RAG")
st.caption("Query MAS, FCA, and IAIS regulatory documents in natural language.")

# TODO: implement query interface
# TODO: implement source display
# TODO: implement citation rendering
