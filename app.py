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

def render_badges(skill_list):
    badges_html = ""
    for s in skill_list:
        badges_html += f"<span class='badge'>{s}</span> "
    st.markdown(badges_html, unsafe_allow_html=True)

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
    render_badges(["Python", "NumPy", "Pandas", "SciPy", "Matplotlib", "Seaborn", "Plotly", "Scikit-learn"])

with s_col2:
    st.markdown("#### 📊 Data Analytics & BI")
    render_badges(["Microsoft Excel", "SQL", "PostgreSQL", "Power BI", "Data Cleaning", "Statistical Analysis"])

with s_col3:
    st.markdown("#### 🛠️ Development Tools")
    render_badges(["Jupyter Notebook", "VS Code", "GitHub", "Anaconda", "Streamlit"])

st.divider()

st.header("🚀 Featured Data Analytics Projects")

with st.container():
    st.markdown("### 1. Interactive Data Visualization & Analysis App (Python & Streamlit)")
    st.write(
        "**Overview:** Built and deployed an interactive web-based data analytics application using Python, "
        "leveraging **Matplotlib** for clear visual storytelling and **Streamlit** for live user interaction."
    )
    st.markdown(
        "- **Key Focus:** Exploratory Data Analysis (EDA), custom chart generation, and transforming raw datasets into visual summaries.\n"
        "- **Tools Used:** Python, Matplotlib, Streamlit"
    )
    st.link_button("🌐 View Live Streamlit App", "https://testpython-8fpx77gfslvzzqrh46dymw.streamlit.app/")

st.markdown("---")

with st.container():
    st.markdown("### 2. Business Intelligence & Interactive Dashboards (Power BI)")
    st.write(
        "**Overview:** A collection of end-to-end Business Intelligence projects designed to track KPIs, "
        "uncover operational trends, and support data-driven business decisions."
    )
    st.markdown(
        "- **Key Focus:** Data modeling, DAX measures, interactive slicers, and executive-ready reporting.\n"
        "- **Tools Used:** Power BI, Data Modeling, DAX"
    )
    st.link_button("📂 Explore BI Projects on GitHub", "https://github.com/Margi-Shah-ms/BI_PROJECTS")

st.markdown("---")

with st.container():
    st.markdown("### 3. Hospital Operations & Patient Analytics Dashboard (Microsoft Excel)")
    st.write(
        "**Overview:** Built a comprehensive healthcare analytics dashboard in Excel to monitor hospital performance, "
        "patient metrics, and resource utilization."
    )
    st.markdown(
        "- **Key Focus:** Data cleaning, Pivot Tables, dynamic charts, and KPI tracking for healthcare decision-making.\n"
        "- **Tools Used:** Microsoft Excel, Pivot Tables, Data Visualization"
    )
    st.link_button("📂 View Hospital Dashboard on GitHub", "https://github.com/Margi-Shah-ms/Excel_Projects/tree/main/hospital_dashboard")

st.divider()

st.header("🎯 Current Focus & Goals")
st.markdown("""
- 🔭 Building end-to-end **Data Analytics and Power BI** portfolio case studies.
- 📈 Deepening expertise in **SQL querying, statistical analysis, and business storytelling**.
- 🎯 Seeking opportunities as a **Data Analyst / Business Intelligence Analyst** to solve real-world data problems.
""")

st.divider()

st.header("📬 Get In Touch")
st.write("Looking for a dedicated Data Analyst intern or entry-level team member? Let's connect!")

c1, c2, c3 = st.columns(3)
with c1:
    st.link_button("💼 LinkedIn Profile", "https://www.linkedin.com/in/margi-shah-18843833b/", use_container_width=True)
with c2:
    st.link_button("💻 GitHub Profile", "https://github.com/Margi-Shah-ms", use_container_width=True)
with c3:
    st.link_button("📧 Email Me", "mailto:shahmargi881@gmail.com", use_container_width=True)
