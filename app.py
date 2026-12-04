import streamlit as st

st.set_page_config(
    page_title="Margi Shah | Data Analyst Portfolio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    .main {
        padding-top: 1.5rem;
    }
    .project-card {
        background-color: #1E2129;
        padding: 1.4rem;
        border-radius: 12px;
        border: 1px solid #2E3340;
        margin-bottom: 1.2rem;
    }
    .badge {
        display: inline-block;
        padding: 0.25rem 0.65rem;
        margin: 0.2rem 0.2rem 0.2rem 0;
        font-size: 0.85rem;
        font-weight: 600;
        border-radius: 6px;
        background-color: #262A36;
        color: #E0E6F0;
        border: 1px solid #3B4254;
    }
    </style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("Margi Shah")
    st.caption("🎓 BSc Data Science Graduate | Aspiring Data Analyst")
    st.markdown("📍 India")
    st.divider()

    st.subheader("🔗 Connect With Me")
    st.markdown("💼 [LinkedIn](https://www.linkedin.com/in/margi-shah-18843833b/)")
    st.markdown("💻 [GitHub](https://github.com/Margi-Shah-ms)")
    st.markdown("🚀 [Streamlit Cloud](https://share.streamlit.io/user/margi-shah-ms)")
    st.markdown("📧 [shahmargi881@gmail.com](mailto:shahmargi881@gmail.com)")
    st.divider()

    st.info("Open to Data Analyst, BI Analyst, and Data Science internships or entry-level roles.")

st.title("👋 Hi, I'm Margi Shah!")
st.subheader("BSc Data Science Graduate | Aspiring Data Analyst")

st.write(
    "I enjoy exploring data, discovering meaningful patterns, and transforming raw information into "
    "actionable business insights. Passionate about **Data Science, Data Analytics, and Business Intelligence**, "
    "I continuously sharpen my skills through hands-on projects in Python, SQL, Power BI, and Excel."
)

col1, col2, col3 = st.columns(3)
col1.metric("Focus Area", "Data Analytics & BI")
col2.metric("Core Stack", "Python • SQL • Power BI • Excel")
col3.metric("Portfolio Projects", "3 Featured Domains")

st.divider()

st.header("💻 Tech Stack & Tools")

s_col1, s_col2, s_col3 = st.columns(3)

with s_col1:
    st.markdown("#### 🐍 Programming & Data Science")
    skills_ds = ["Python", "NumPy", "Pandas", "SciPy", "Matplotlib", "Seaborn", "Plotly", "Scikit-learn"]
    st.markdown(" ".join([f"<span class='badge'>{s}</span>" for s in skills_ds]), unsafe_allow_html=True)

with s_col2:
    st.markdown("#### 📊 Data Analytics & BI")
    skills_bi = ["Microsoft Excel", "SQL", "PostgreSQL", "Power BI", "Data Cleaning", "Statistical Analysis"]
    st.markdown(" ".join([f"<span class='badge'>{s}</span>" for s in skills_bi]), unsafe_allow_html=True)

with s_col3:
    st.markdown("#### 🛠️ Development Tools")
    skills_tools = ["Jupyter Notebook", "VS Code", "GitHub", "Anaconda", "Streamlit"]
    st.markdown(" ".join([f"<span class='badge'>{s}</span>" for
