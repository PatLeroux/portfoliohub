import streamlit as st

st.set_page_config(
    page_title="PortfolioHub",
    page_icon="📈",
    layout="wide",
)

st.title("📈 PortfolioHub")

st.metric("Valeur du CELI", "--")

st.divider()

col1, col2, col3 = st.columns(3)

col1.metric("FFN", "--")
col2.metric("XEQT", "--")
col3.metric("ZGLD", "--")

st.divider()

st.caption("Dernière synchronisation : Jamais")