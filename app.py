import streamlit as st

st.set_page_config(page_title="Margi Shah | Data & BI Portfolio", page_icon="📊", layout="wide")

GITHUB = "https://github.com/Margi-Shah-ms"
LINKEDIN = "https://www.linkedin.com/in/margi-shah-18843833b/"
EMAIL = "shahmargi881@gmail.com"
EXCEL_REPO = f"{GITHUB}/Excel_Projects"
SUPPLY_CHAIN_REPO = f"{GITHUB}/Supply_Chain_BI_SQL"
PAGES = ["Home", "About", "Projects", "Skills", "Contact"]
CATEGORIES = ["All", "BI + SQL", "Power BI", "Machine Learning", "SQL", "Python", "Excel"]

PROJECTS = [
    {"name": "DataCo Smart Supply Chain Analytics", "category": "BI + SQL", "featured": True, "highlight": True,
     "description": "End-to-end PostgreSQL validation and 3-page dark glassmorphism Power BI dashboard covering $36.78M sales, 15% margin gap analysis, express shipping delays, and TRANSFER fraud/cancellation risk.",
     "tools": ["BI + SQL", "PostgreSQL", "Power BI", "DAX"],
     "url": SUPPLY_CHAIN_REPO},
    {"name": "Superstore Sales & Profit Analysis", "category": "Power BI", "featured": True,
     "description": "An interactive report exploring sales and profit performance.",
     "tools": ["Power BI", "DAX", "Visualization"],
     "url": f"{GITHUB}/BI_PROJECTS/tree/main/Superstore"},
    {"name": "Amazon Product Sales Analysis", "category": "Python", "featured": True,
     "description": "Exploratory analysis of Amazon product data covering cleaning, category-wise pricing and discounts, customer ratings and outlier detection, with an interactive dashboard.",
     "tools": ["Python", "Pandas", "Plotly", "Streamlit"],
     "url": "https://github.com/Margi-Shah-ms/Amazon_Sales_Analysis",
     "demo": "https://amazonsalesanalysis-femzajgg5lusdvuopq6djq.streamlit.app/"},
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
    "Business intelligence": ["Microsoft Excel", "Power BI", "DAX", "KPI Reporting", "Dashboard Design", "Data Visualization"],
    "Tools & workflow": ["Jupyter Notebook", "VS Code", "GitHub", "Anaconda", "Streamlit"],
}

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
.stApp{background:#f5faf9;color:#12312e;font-family:'Inter',sans-serif}
.stApp p,.stApp li,.stApp label{color:#3d5652}
[data-testid="stHeader"]{background:transparent}
.block-container{max-width:1100px;padding-top:3.5rem;padding-bottom:3rem}
h1,h2,h3{font-family:'Inter',sans-serif!important;color:#12312e!important}

/* Saare buttons: dark mode mein bhi black nahi honge */
[data-testid^="stBaseButton"],[data-testid^="stBaseLinkButton"]{background:#fff!important;border:1.5px solid #0f766e!important;border-radius:99px!important}
[data-testid^="stBaseButton"] *,[data-testid^="stBaseLinkButton"] *{color:#0f766e!important;font-weight:600}
[data-testid$="-primary"]{background:#0f766e!important}
[data-testid$="-primary"] *{color:#fff!important}
[data-testid^="stBaseButton"]:hover,[data-testid^="stBaseLinkButton"]:hover{box-shadow:0 4px 14px #0f766e40}
[data-testid="stCode"] pre,[data-testid="stCode"] code{background:#e6f4f1!important;color:#12312e!important}

.brand{font-weight:800;font-size:1.25rem;color:#12312e;text-align:center}
.hero{background:linear-gradient(135deg,#0f766e,#134e4a);padding:3.2rem 2rem;border-radius:24px;text-align:center;margin:.5rem 0 1rem}
.hero h1{color:#fff!important;font-size:clamp(2.2rem,5vw,3.6rem);line-height:1.15}
.hero p{color:#d9f3ee!important;line-height:1.7;max-width:650px;margin:0 auto 1rem}
.hero .eyebrow{color:#fcd34d}
.tag{display:inline-block;padding:6px 13px;border-radius:99px;background:#ffffff1f;color:#fff;font-size:.8rem;margin:4px}

.eyebrow{color:#0f766e;font-size:.75rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase}
.title{font-size:1.9rem;font-weight:800;color:#12312e;margin:.2rem 0 1rem}
.card,.info{background:#fff;border:1px solid #d5e8e4;border-radius:18px;padding:1.3rem;box-shadow:0 6px 20px #0f766e0f}
.card{min-height:235px;border-left:5px solid #f59e0b;margin-bottom:.4rem}
.card.featured-hybrid{background:linear-gradient(180deg,#ffffff 0%,#f0fdfa 100%);border:1.5px solid #0f766e;border-left:6px solid #0f766e}
.card-top{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap}
.badge-hybrid{display:inline-block;background:#112A3E;color:#00E5FF;padding:3px 10px;border-radius:99px;font-size:.7rem;font-weight:700;letter-spacing:.06em}
.card h3{font-size:1.1rem;margin:.4rem 0}
.card p,.info span{color:#5b736f!important;font-size:.92rem;line-height:1.6}
.info{margin-bottom:.6rem;min-height:125px}
.info strong{display:block;margin-bottom:.4rem;color:#12312e}
.tech{display:inline-block;background:#e6f4f1;color:#0f5f58;padding:4px 10px;border-radius:99px;font-size:.74rem;margin:3px 4px 0 0}
.footer{text-align:center;color:#6b827e;border-top:1px solid #d5e8e4;padding-top:1.5rem;margin-top:3rem;font-size:.82rem}
</style>
""", unsafe_allow_html=True)


def go_to(page, category="All"):
    st.session_state.page = page
    st.session_state.category = category


def heading(eyebrow, title):
    st.markdown(f"<div class='eyebrow'>{eyebrow}</div><div class='title'>{title}</div>", unsafe_allow_html=True)


def info_box(title, text):
    st.markdown(f"<div class='info'><strong>{title}</strong><span>{text}</span></div>", unsafe_allow_html=True)


def tags(items, css_class="tech"):
    return "".join(f"<span class='{css_class}'>{item}</span>" for item in items)


def show_projects(items):
    for start in range(0, len(items), 2):
        for col, p in zip(st.columns(2, gap="large"), items[start:start + 2]):
            with col:
                card_cls = "card featured-hybrid" if p.get("highlight") else "card"
                ribbon = "<span class='badge-hybrid'>BI + SQL</span>" if p.get("highlight") else ""
                st.markdown(
                    f"<div class='{card_cls}'><div class='card-top'><div class='eyebrow'>{p['category']}</div>{ribbon}</div>"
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
    heading("Browse by subject", "Choose a subject to explore")
    areas = [
        ("BI + SQL", "🧩", "End-to-end SQL + BI case studies."),
        ("Power BI", "📊", "Interactive business reports."),
        ("Machine Learning", "🤖", "Customer segmentation work."),
        ("SQL", "🗄️", "Database queries and design."),
        ("Python", "🐍", "Data apps and visualization."),
        ("Excel", "📗", "Dashboards and analysis."),
    ]
    areas.append(("All", "📁", "Every project in one place."))
    for start in range(0, len(areas), 3):
        for col, (name, icon, text) in zip(st.columns(3), areas[start:start + 3]):
            count = len([p for p in PROJECTS if name in ("All", p["category"])])
            label = "All projects" if name == "All" else name
            with col:
                info_box(f"{icon} {label}", text)
                st.button(f"View {count} project{'s' if count != 1 else ''} →", key=f"subject_{name}",
                          on_click=go_to, args=("Projects", name), width="stretch")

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
    st.session_state.setdefault("category", "All")
    heading("Portfolio", "Explore my projects")
    category = st.session_state.category
    with st.container(horizontal=True):
        for name in CATEGORIES:
            st.button(name, key=f"filter_{name}", type="primary" if name == category else "secondary",
                      on_click=go_to, args=("Projects", name))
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


st.session_state.setdefault("page", "Home")
page = st.session_state.page

st.markdown("<div class='brand'>MARGI SHAH</div>", unsafe_allow_html=True)
with st.container(horizontal=True, horizontal_alignment="center"):
    for name in PAGES:
        st.button(name, key=f"nav_{name}", type="primary" if name == page else "secondary",
                  on_click=go_to, args=(name,))

{"Home": home_page, "About": about_page, "Projects": projects_page,
 "Skills": skills_page, "Contact": contact_page}[page]()

st.markdown("<div class='footer'>MARGI SHAH · DATA & BI PORTFOLIO · 2027</div>", unsafe_allow_html=True)
