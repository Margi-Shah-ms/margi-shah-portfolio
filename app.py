import streamlit as st

st.set_page_config(
    page_title="Margi Shah | Data Analyst Portfolio",
    page_icon="📊",
    layout="wide",
)

with st.sidebar:
    st.title("Margi Shah")
    st.caption("BSc Data Science Graduate | Aspiring Data Analyst")
    st.write("📍 India")
    st.success("Open to Data Analyst & BI roles")
    st.divider()
    st.subheader("Connect")
    st.link_button(
        "LinkedIn",
        "https://www.linkedin.com/in/margi-shah-18843833b/",
        use_container_width=True,
    )
    st.link_button(
        "GitHub",
        "https://github.com/Margi-Shah-ms",
        use_container_width=True,
    )
    st.link_button(
        "Streamlit Profile",
        "https://share.streamlit.io/user/margi-shah-ms",
        use_container_width=True,
    )
    st.write("📧 shahmargi881@gmail.com")

st.title("Hi, I'm Margi Shah")
st.subheader("BSc Data Science Graduate | Aspiring Data Analyst")
st.write(
    "I enjoy exploring data, finding meaningful patterns, and turning raw information "
    "into clear insights using Python, SQL, Power BI, and Excel."
)

c1, c2, c3 = st.columns(3)
c1.metric("Focus", "Data & BI Analytics")
c2.metric("Core Stack", "Python • SQL • Power BI")
c3.metric("Spreadsheets & Viz", "Excel • Matplotlib")

st.divider()
st.header("Skills & Tools")

s1, s2, s3 = st.columns(3)
with s1:
    with st.container(border=True):
        st.subheader("Programming & Data Science")
        st.write("Python, NumPy, Pandas, SciPy, Matplotlib, Seaborn, Plotly, Scikit-learn")
with s2:
    with st.container(border=True):
        st.subheader("Data Analytics & BI")
        st.write("Microsoft Excel, SQL, PostgreSQL, Power BI, Data Cleaning, Statistical Analysis")
with s3:
    with st.container(border=True):
        st.subheader("Development Tools")
        st.write("Jupyter Notebook, VS Code, GitHub, Anaconda, Streamlit")

st.divider()
st.header("Featured Projects")

filter_choice = st.radio(
    "Filter by tool",
    ["All", "Machine Learning", "Python & Streamlit", "Power BI", "Excel"],
    horizontal=True,
)

if filter_choice in ("All", "Machine Learning", "Python & Streamlit"):
    with st.container(border=True):
        st.subheader("Customer Segmentation & Feedback Analysis (GMM)")
        st.write(
            "Segmented customers using Gaussian Mixture Models (GMM), AIC/BIC cluster selection, "
            "PCA visualization, and feedback keyword analysis in an interactive Streamlit app."
        )
        col_btn1, col_btn2 = st.columns([1, 1])
        with col_btn1:
            st.link_button(
                "Open Live App",
                "https://mlproject-yksfb7tsumxo42apbxx7fq.streamlit.app/",
            )
        with col_btn2:
            st.link_button(
                "View on GitHub",
                "https://github.com/Margi-Shah-ms/ML_Project/tree/main/GMM",
            )

if filter_choice in ("All", "Python & Streamlit"):
    with st.container(border=True):
        st.subheader("Interactive Data Visualization & Analysis App")
        st.write(
            "Built an interactive web app in Python using Matplotlib and Streamlit to explore and visualize data."
        )
        st.link_button(
            "Open Live App",
            "https://testpython-8fpx77gfslvzzqrh46dymw.streamlit.app/",
        )

if filter_choice in ("All", "Power BI"):
    with st.container(border=True):
        st.subheader("Business Intelligence & Interactive Dashboards")
        st.write("Power BI projects focused on KPIs, trend tracking, and data-driven decision support.")
        st.link_button(
            "View BI Projects on GitHub",
            "https://github.com/Margi-Shah-ms/BI_PROJECTS",
        )

if filter_choice in ("All", "Excel"):
    with st.container(border=True):
        st.subheader("Hospital Operations & Patient Analytics Dashboard")
        st.write(
            "Excel dashboard designed to organize healthcare data and monitor operational and patient metrics."
        )
        st.link_button(
            "View Hospital Dashboard on GitHub",
            "https://github.com/Margi-Shah-ms/Excel_Projects/tree/main/hospital_dashboard",
        )

st.divider()
st.header("Get In Touch")
st.code("shahmargi881@gmail.com", language=None)
