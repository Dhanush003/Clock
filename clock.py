import streamlit as st
import streamlit.components.v1 as components
st.set_page_config(page_title="NOVA TIME", page_icon="🕐", layout="centered")
st.markdown("<h1 style='text-align:center; color:#ff00cc;'>NOVA TIME</h1>", unsafe_allow_html=True)
html_code = """<h2 style='text-align:center;color:white;'>🕐 CLOCK - WORKING!</h2><p style='text-align:center;color:#aaa;'>If you see this, Streamlit is fixed. Next we will add full design.</p>"""
components.html(html_code, height=200)
