import streamlit as st

st.set_page_config(page_title="Margi Shah | Data & BI Portfolio", page_icon="📊", layout="wide")

GITHUB = "https://github.com/Margi-Shah-ms"
LINKEDIN = "https://www.linkedin.com/in/margi-shah-18843833b/"
EMAIL = "shahmargi881@gmail.com"
EXCEL_REPO = f"{GITHUB}/Excel_Projects"
PAGES = ["Home", "About", "Projects", "Skills", "Contact"]
CATEGORIES = ["All", "Power BI", "Machine Learning", "SQL", "Python", "Excel"]

# "featured": True wale projects hi Home page par dikhte hain
PROJECTS = [
    {"name": "Superstore Sales & Profit Analysis", "category": "Power BI", "featured": True,
     "description": "An interactive report exploring sales and profit performance.",
     "tools": ["Power BI", "DAX", "Visualization"],
     "url": f"{GITHUB}/BI_PROJECTS/tree/main/Superstore"},
    {"name": "Customer Segmentation & Feedback Analysis", "category": "Machine Learning", "featured": True,
     "description": "Customer segmentation with Gaussian Mixture Models, AIC/BIC model selection, PCA visualization and feedback keyword analysis.",
     "tools": ["Python", "GMM", "PCA", "Scikit-learn"],
     "url": f"{GITHUB}/ML_Project/tree/main/GMM",
     "demo": "https://mlproject-yksfb7tsumxo42apbxx7fq.streamlit.app/"},
    {"name": "Library Management System", "category": "SQL", "featured": True,
     "description": "A PostgreSQL project applying relational database concepts to library records and operations.",
     "tools": ["SQL", "PostgreSQL"],
     "url": f"{GITHUB}/SQL_Test"},
    {"name": "Hospital Operations & Patient Dashboard", "category": "Excel", "featured": True,
     "description": "A dashboard that organizes healthcare data to monitor patient and operational metrics.",
     "tools": ["Excel", "Data Cleaning", "Dashboard"],
     "url": f"{EXCEL_REPO}/tree/main/hospital_dashboard"},
    {"name": "Interactive Data Visualization App", "category": "Python",
     "description": "A Streamlit application for interactive data exploration and visualization.",
     "tools": ["Python", "Streamlit", "Matplotlib"],
     "demo": "https://testpython-8fpx77gfslvzzqrh46dymw.streamlit.app/"},
    {"name": "Retail Sales Dashboard", "category": "Excel",
     "description": "A retail case study analysing sales, profit and business performance.",
     "tools": ["Excel", "Business Analysis"],
     "url": EXCEL_REPO},
    {"name": "Data Intelligence Dashboard", "category": "Excel",
     "description": "A dashboard project built in Excel.",
     "tools": ["Excel", "Data Analysis"],
     "url": f"{EXCEL_REPO}/tree/main/data_intelligence_dashboard"},
    {"name": "Analyzer", "category": "Excel",
     "description": "A data analysis exercise built in Excel.",
     "tools": ["Excel", "Analysis"],
     "url": f"{EXCEL_REPO}/tree/main/Analyzer"},
    {"name": "Fundamental Booster", "category": "Excel",
     "description": "Spreadsheet practice focused on Excel fundamentals.",
     "tools": ["Excel", "Spreadsheets"],
     "url": f"{EXCEL_REPO}/tree/main/Fundamental_booster"},
]

SKILLS = {
    "Programming & data science": ["Python", "NumPy", "Pandas", "SciPy", "Matplotlib", "Seaborn", "Plotly", "Scikit-learn"],
    "Analytics & databases": ["SQL", "PostgreSQL", "Data Cleaning", "Exploratory Data Analysis", "Statistical Analysis"],
    "Business intelligence": ["Microsoft Excel", "Power BI", "KPI Reporting", "Dashboard Design", "Data Visualization"],
    "Tools & workflow": ["Jupyter Notebook", "VS Code", "GitHub", "Anaconda", "Streamlit"],
}

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');
.stApp{background:#f6f5f1;color:#17263c;font-family:'DM Sans',sans-serif}
.stApp p,.stApp li,.stApp label{color:#33445c}
.block-container{max-width:1150px;padding-top:3rem;padding-bottom:3rem}
h1,h2,h3{font-family:'Playfair Display',serif!important;color:#17263c!important}

[data-testid="stSidebar"]{background:#17263c}
[data-testid="stSidebar"] h1,[data-testid="stSidebar"] p,[data-testid="stSidebar"] label{color:#f6f5f1!important}
[data-testid="stSidebar"] a{background:#263d59;border:1px solid #49617d}

.hero{background:linear-gradient(135deg,#17263c 0%,#2c4a6b 100%);padding:3rem;border-radius:24px;margin-bottom:1rem}
.hero h1{color:#fff!important;font-size:clamp(2.4rem,5vw,4rem);line-height:1.1;margin:.4rem 0}
.hero p{color:#d8e1eb!important;font-size:1.05rem;line-height:1.7;max-width:680px}
.hero .eyebrow{color:#a9c4dc}
.tag{display:inline-block;padding:6px 13px;border-radius:99px;background:#ffffff14;border:1px solid #ffffff30;color:#e8f0f7;font-size:.8rem;margin:4px 6px 0 0}

.eyebrow{color:#426b91;font-size:.75rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase}
.title{font-family:'Playfair Display',serif;font-size:2rem;color:#17263c;margin:.2rem 0 1rem}
.card,.info{background:#fff;border:1px solid #e4e8ed;border-radius:16px;padding:1.3rem;box-shadow:0 5px 18px #17263c0a}
.card{min-height:215px;border-top:4px solid #426b91;margin-bottom:.4rem}
.card h3{font-size:1.15rem;margin:.4rem 0}
.card p,.info span{color:#64748b!important;font-size:.92rem;line-height:1.6}
.info{margin-bottom:1rem}
.info strong{display:block;margin-bottom:.4rem;color:#17263c}
.tech{display:inline-block;background:#eef3f7;color:#365775;padding:4px 9px;border-radius:7px;font-size:.74rem;margin:3px 4px 0 0}
.footer{text-align:center;color:#718096;border-top:1px solid #e1e6eb;padding-top:1.5rem;margin-top:3rem;font-size:.82rem}
[data-testid="stBaseButton-primary"]{background:#426b91!important;border-color:#426b91!important}
[data-testid="stBaseButton-primary"] p{color:#fff!important}
</style>
""", unsafe_allow_html=True)


def go_to(page):
    st.session_state.page = page


def heading(eyebrow, title):
    st.markdown(f"<div class='eyebrow'>{eyebrow}</div><div class='title'>{title}</div>", unsafe_allow_html=True)


def info_box(title, text):
    st.markdown(f"<div class='info'><strong>{title}</strong><span>{text}</span></div>", unsafe_allow_html=True)


def tags(items, css_class="tech"):
    return "".join(f"<span class='{css_class}'>{item}</span>" for item in items)


def show_projects(items):
    # Har row alag banti hai taaki mobile par order sahi rahe
    for start in range(0, len(items), 2):
        for col, p in zip(st.columns(2, gap="large"), items[start:start + 2]):
            with col:
                st.markdown(
                    f"<div class='card'><div class='eyebrow'>{p['category']}</div>"
                    f"<h3>{p['name']}</h3><p>{p['description']}</p>{tags(p['tools'])}</div>",
                    unsafe_allow_html=True,
                )
                links = [(label, p[key]) for label, key in [("View on GitHub ↗", "url"), ("Live demo ↗", "demo")] if key in p]
                for button_col, (label, link) in zip(st.columns(len(links)), links):
                    button_col.link_button(label, link, width="stretch")


def home_page():
    st.markdown(
        "<div class='hero'><div class='eyebrow'>Data Analytics · Business Intelligence</div>"
        "<h1>Hi, I'm Margi Shah.</h1>"
        "<p>I turn raw data into clear insights and visual stories that support better decisions, "
        "using SQL, Python, Excel and Power BI.</p>"
        + tags(["BSc Data Science Graduate", "Aspiring Data Analyst", "India"], "tag")
        + "</div>",
        unsafe_allow_html=True,
    )
    a, b, _ = st.columns([1, 1, 2])
    a.button("View my projects →", type="primary", on_click=go_to, args=("Projects",), width="stretch")
    b.button("Contact me", on_click=go_to, args=("Contact",), width="stretch")

    st.write("")
    heading("What I do", "From raw data to decisions")
    areas = [
        ("📊 Dashboards & BI", "Reports and dashboards in Power BI and Excel."),
        ("🔍 Data Analysis", "Cleaning and exploring data with SQL, Python and Pandas."),
        ("🤖 Machine Learning", "Foundational workflows such as customer segmentation."),
    ]
    for col, (title, text) in zip(st.columns(3), areas):
        with col:
            info_box(title, text)

    st.write("")
    heading("Selected work", "Featured projects")
    show_projects([p for p in PROJECTS if p.get("featured")])
    st.button(f"See all {len(PROJECTS)} projects →", on_click=go_to, args=("Projects",))


def about_page():
    heading("About", "A little more about me")
    st.write("I enjoy exploring datasets, finding patterns and turning analysis into insights people can understand. "
             "I am interested in how data and technology support business decisions.")
    st.write("I have completed a **BSc in Data Science** and keep building practical skills through "
             "coursework, assignments and independent projects.")
    st.markdown("- Data cleaning, preparation and exploratory data analysis\n"
                "- Statistical analysis and data visualization\n"
                "- SQL querying and relational database concepts\n"
                "- Excel dashboards and Power BI reporting\n"
                "- Foundational machine learning workflows")
    details = [("Education", "BSc Data Science Graduate"), ("Career direction", "Data Analyst · BI Analyst"), ("Based in", "India")]
    for col, (title, text) in zip(st.columns(3), details):
        with col:
            info_box(title, text)


def projects_page():
    heading("Portfolio", "Explore my projects")
    category = st.radio("Filter projects", CATEGORIES, horizontal=True)
    selected = [p for p in PROJECTS if category in ("All", p["category"])]
    st.caption(f"Showing {len(selected)} of {len(PROJECTS)} projects")
    show_projects(selected)
    st.link_button("Browse all repositories on GitHub ↗", GITHUB)


def skills_page():
    heading("Toolkit", "Skills & technologies")
    for title, items in SKILLS.items():
        info_box(title, tags(items))


def contact_page():
    heading("Contact", "Let's connect")
    st.write("I'm open to opportunities. Feel free to reach out.")
    a, b = st.columns(2, gap="large")
    with a:
        info_box("Email", "Copy the address below or open your mail app.")
        st.code(EMAIL, language=None)
        st.link_button("Send an email ↗", f"mailto:{EMAIL}", width="stretch")
    with b:
        info_box("Professional profiles", "My background and repositories.")
        st.link_button("LinkedIn ↗", LINKEDIN, width="stretch")
        st.link_button("GitHub ↗", GITHUB, width="stretch")


with st.sidebar:
    st.title("MS.")
    st.markdown("**MARGI SHAH**  \nData & Business Intelligence")
    st.divider()
    page = st.radio("Navigation", PAGES, key="page", label_visibility="collapsed")
    st.divider()
    st.link_button("LinkedIn ↗", LINKEDIN, width="stretch")
    st.link_button("GitHub ↗", GITHUB, width="stretch")

{"Home": home_page, "About": about_page, "Projects": projects_page,
 "Skills": skills_page, "Contact": contact_page}[page]()

st.markdown("<div class='footer'>MARGI SHAH · DATA & BI PORTFOLIO · 2026</div>", unsafe_allow_html=True)
