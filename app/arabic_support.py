# arabic_support.py
import streamlit as st

def support_arabic_text(all: bool = False):
    """
    Inject CSS to support RTL Arabic text in Streamlit
    """
    if all:
        st.markdown(
            """
            <style>
            * {
                direction: rtl;
                text-align: right;
                font-family: 'Arial', 'Tahoma', sans-serif;
            }
            </style>
            """,
            unsafe_allow_html=True
        )
