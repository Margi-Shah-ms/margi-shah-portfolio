import streamlit as st

st.set_page_config(
    page_title="Margi Shah | Data Analyst Portfolio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    .main {
        padding-top: 1.2rem;
    }

    .hero-box {
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.16), rgba(16, 185, 129, 0.10));
        border: 1px solid rgba(96, 165, 250, 0.30);
        border-radius: 18px;
        padding: 2.2rem 2rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.22);
    }

    .role-pill {
        display: inline-block;
        background: rgba(59, 130, 246, 0.18);
        color: #93C5FD;
        border: 1px solid rgba(96, 165, 250, 0.35);
        padding: 0.3rem 0.85rem;
        border-radius: 999px;
        font-size: 0.85rem;
        font-weight: 600;
        margin-bottom: 0.9rem;
    }

    .hero-title {
        font-size: 2.4rem;
        font-weight: 800;
        line-height: 1.15;
        margin: 0 0 0.6rem 0;
        background: linear-gradient(90deg, #FFFFFF 0%, #93C5FD 60%, #6EE7B7 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
