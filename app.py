import streamlit as st
from templates import IndexUI


st.set_page_config(
    page_title="Comércio Eletrônico",
    layout="wide"
)

IndexUI.main()