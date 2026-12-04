import streamlit as st

st.set_page_config(page_title="Margi Shah | Data & BI Portfolio", page_icon="📊", layout="wide")

GITHUB = "https://github.com/Margi-Shah-ms"
LINKEDIN = "https://www.linkedin.com/in/margi-shah-18843833b/"
EMAIL = "shahmargi881@gmail.com"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');
:root{--ink:#17263c;--muted:#64748b;--paper:#f6f5f1;--blue:#426b91}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
.stApp{background:var(--paper);color:var(--ink)}
.block-container{max-width:1200px;padding-top:2rem;padding-bottom:4rem}
[data-testid="stSidebar"]{background:#17263c}
[data-testid="stSidebar"] *{color:#f6f5f1!important}
h1,h2,h3,.serif{font-family:'Playfair Display',serif!important;color:var(--ink)}
.hero{background:#17263c;color:#f8f7f3;padding:3.2rem;border-radius:24px;position:relative;overflow:hidden}
.hero h1{color:white;font-size:clamp(2.8rem,6vw,4.8rem);line-height:1.05;margin:.5rem 0 1rem}
.hero p{color:#d8e1eb;font-size:1.05rem;line-height:1.8;max-width:700px}
.eyebrow,.kicker{color:#426b91;font-size:.76rem;font-weight:700;letter-spacing:.15em;text-transform:uppercase}
.hero .eyebrow{color:#a9c4dc}
.tag{display:inline-block;padding:7px 12px;border-radius:99px;background:#263d59;color:#dce8f3;font-size:.78rem;margin:5px 5px 0 0;border:1px solid #49617d}
.orb{position:absolute;width:250px;height:250px;border:1px solid #526984;border-radius:50%;right:-65px;top:-75px;box-shadow:0 0 0 32px #ffffff08,0 0 0 65px #ffffff05}
.section-title{font-family:'Playfair Display',serif;font-size:2.1rem;color:#17263c;margin:.2rem 0 .45rem}
.copy{color:#64748b;line-height:1.7;margin-bottom:1.3rem}
.card,.info{background:white;border:1px solid #e4e8ed;border-radius:17px;padding:1.25rem;box-shadow:0 5px 20px #17263c08}
.card{min-height:220px}
.card h3{font-size:1.16rem;margin:.55rem 0}
.card p,.info span{color:#64748b;font-size:.9rem;line-height:1.65}
.kind{color:#426b91;font-size:.72rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
.tech{display:inline-block;background:#eef3f7;color:#365775;padding:5px 9px;border-radius:7px;font-size:.72rem;margin:3px}
.info{min-height:115px}
.info strong{display:block;margin-bottom:.4rem}
div.stLinkButton>a,div.stButton>button{border-radius:10px;font-weight:600}
div.stButton>button[kind="primary"]{background:#426b91;border-color:#426b91}
.footer{text-align:center;color:#718096;border-top:1px solid #e1e6eb;padding:1.5rem;font-size:.82rem}
</style>
""", unsafe_allow_html=True)

projects = [
 {"name":"Hospital Operations & Patient Dashboard","category":"Excel","description":"An Excel dashboard for organizing healthcare data and monitoring patient and operational metrics.","tools":["Excel","Data Cleaning","Dashboard"],"url":"https://github.com/Margi-Shah-ms/Excel_Projects/tree/main/hospital_dashboard"},
 {"name":"Data Intelligence Dashboard","category":"Excel","description":"An individual Excel project folder. Explore the repository for its workbook and supporting project files.","tools":["Excel","Data Analysis"],"url":"https://github.com/Margi-Shah-ms/Excel_Projects/tree/main/data_intelligence_dashboard"},
 {"name":"Analyzer","category":"Excel","description":"A separate project folder in the Excel portfolio. Open the repository to inspect the work and files.","tools":["Excel","Analysis"],"url":"https://github.com/Margi-Shah-ms/Excel_Projects/tree/main/Analyzer"},
 {"name":"Fundamental Booster","category":"Excel","description":"An individual spreadsheet project folder from the Excel repository.","tools":["Excel","Spreadsheets"],"url":"https://github.com/Margi-Shah-ms/Excel_Projects/tree/main/Fundamental_booster"},
 {"name":"Retail Sales Dashboard","category":"Excel","description":"Retail sales case study work involving sales, profit and business performance analysis.","tools":["Excel","Business Analysis"],"url":"https://github.com/Margi-Shah-ms/Excel_Projects"},
 {"name":"Superstore Sales & Profit Analysis","category":"Power BI","description":"Business intelligence project focused on exploring sales and profit performance through an interactive report.","tools":["Power BI","DAX","Visualization"],"url":"https://github.com/Margi-Shah-ms/BI_PROJECTS/tree/main/Superstore"},
 {"name":"Customer Segmentation & Feedback Analysis","category":"Machine Learning","description":"Customer segmentation with Gaussian Mixture Models, AIC/BIC selection, PCA visualization and feedback keyword analysis.","tools":["Python","GMM","PCA","Scikit-learn"],"url":"https://github.com/Margi-Shah-ms/ML_Project/tree/main/GMM"},
 {"name":"Library Management SQL Project","category":"SQL","description":"A PostgreSQL project using relational database concepts for library records and operations.","tools":["SQL","PostgreSQL"],"url":"https://github.com/Margi-Shah-ms/SQL_Test"},
 {"name":"Interactive Data Visualization App","category":"Python","description":"A Python and Streamlit application for interactive data exploration and visualization.","tools":["Python","Streamlit","Matplotlib"],"url":"https://testpython-8fpx77gfslvzzqrh46dymw.streamlit.app/"},
 {"name":"Customer Segmentation Live App","category":"Python","description":"An interactive application presenting the customer segmentation and feedback analysis workflow.","tools":["Python","Streamlit","GMM"],"url":"https://mlproject-yksfb7tsumxo42apbxx7fq.streamlit.app/"},
]

with st.sidebar:
    st.markdown("<h1 style='color:white'>MS.</h1>",unsafe_allow_html=True)
    st.markdown("**MARGI SHAH**")
    st.caption("DATA & BUSINESS INTELLIGENCE")
    st.divider()
    page=st.radio("NAVIGATION",["Home","About","Projects","Skills","Contact"],label_visibility="collapsed")
    st.divider()
    st.markdown("**LET'S CONNECT**")
    st.link_button("LinkedIn ↗",LINKEDIN,use_container_width=True)
    st.link_button("GitHub ↗",GITHUB,use_container_width=True)
    st.caption("India · Open to opportunities")

def heading(kicker,title,copy=""):
    st.markdown(f"<div class='kicker'>{kicker}</div><div class='section-title'>{title}</div><div class='copy'>{copy}</div>",unsafe_allow_html=True)

def show_projects(items):
    if not items:
        st.info("No projects in this category yet.")
        return
    cols=st.columns(2,gap="large")
    for i,p in enumerate(items):
        with cols[i%2]:
            tags="".join(f"<span class='tech'>{t}</span>" for t in p["tools"])
            st.markdown(f"<div class='card'><div class='kind'>{p['category']} / FEATURED WORK</div><h3>{p['name']}</h3><p>{p['description']}</p>{tags}</div>",unsafe_allow_html=True)
            st.link_button("Explore project ↗",p["url"],use_container_width=True)
            st.write("")

if page=="Home":
    st.markdown("""
    <div class="hero"><div class="orb"></div><div class="eyebrow">DATA ANALYTICS · BUSINESS INTELLIGENCE</div>
    <h1>Hi, I'm Margi<br>Shah.</h1>
    <p>I turn raw data into meaningful insights, clear visual stories and practical business understanding. I enjoy exploring data, asking better questions and building solutions that support informed decisions.</p>
    <span class="tag">BSc Data Science Graduate</span><span class="tag">Aspiring Data Analyst</span><span class="tag">India</span></div>
    """,unsafe_allow_html=True)
    st.write("")
    a,b=st.columns([1.2,.8],gap="large")
    with a:
        heading("A LITTLE ABOUT MY WORK","Curious by nature. Analytical by approach.","My work brings together data analysis, visualization and business-focused problem solving.")
        st.write("I work with Python, SQL, Excel and Power BI to clean, explore, analyze and communicate data. Through hands-on projects, I am building a strong foundation in analytics and business intelligence.")
        st.link_button("Explore my projects ↗",GITHUB,type="primary")
    with b:
        st.markdown("<div class='info'><strong>My focus</strong><span>Data Analytics<br>Business Intelligence<br>Data Visualization<br>Applied Machine Learning</span></div><br><div class='info'><strong>My approach</strong><span>Understand the problem → Explore the data → Find patterns → Communicate insights</span></div>",unsafe_allow_html=True)
    st.write("")
    heading("SELECTED WORK","Projects that show how I think","A selection of work across analytics, spreadsheets, databases and machine learning.")
    show_projects([p for p in projects if p["category"] in ["Excel","Power BI","Machine Learning","SQL"]][:4])

elif page=="About":
    heading("ABOUT","A little more about me","A data science graduate building practical skills in analytics and business intelligence.")
    st.write("I enjoy exploring datasets, discovering patterns and translating analysis into understandable insights. I am interested in the intersection of data, technology and business decision-making.")
    st.write("I have completed a **BSc in Data Science** and continue to strengthen my practical knowledge through coursework, assignments and independent projects.")
    st.markdown("- Data cleaning, preparation and exploratory data analysis\n- Statistical analysis and data visualization\n- SQL querying and relational database concepts\n- Excel-based analysis and dashboards\n- Power BI reporting and business intelligence\n- Foundational machine learning workflows")
    c1,c2,c3=st.columns(3)
    for col,title,desc in [(c1,"Education","BSc Data Science Graduate"),(c2,"Career direction","Data Analyst · BI Analyst"),(c3,"Based in","India")]:
        with col: st.markdown(f"<div class='info'><strong>{title}</strong><span>{desc}</span></div>",unsafe_allow_html=True)

elif page=="Projects":
    heading("PORTFOLIO","Explore my projects","Browse projects by discipline. Each card links to its GitHub repository or live application.")
    category=st.selectbox("Filter projects",["All","Excel","Python","SQL","Power BI","Machine Learning"])
    selected=projects if category=="All" else [p for p in projects if p["category"]==category]
    st.caption(f"Showing {len(selected)} project entries")
    show_projects(selected)
    st.divider()
    st.markdown("**Browse complete repositories**")
    repos=[("Excel Projects","https://github.com/Margi-Shah-ms/Excel_Projects"),("Python Profile",GITHUB),("SQL Project","https://github.com/Margi-Shah-ms/SQL_Test"),("Power BI Projects","https://github.com/Margi-Shah-ms/BI_PROJECTS"),("Machine Learning","https://github.com/Margi-Shah-ms/ML_Project"),("Superstore","https://github.com/Margi-Shah-ms/BI_PROJECTS/tree/main/Superstore")]
    cols=st.columns(3)
    for i,(name,url) in enumerate(repos):
        with cols[i%3]: st.link_button(name+" ↗",url,use_container_width=True)

elif page=="Skills":
    heading("TOOLKIT","Skills & technologies","Tools used in coursework, practice and project work. These are not proficiency rankings.")
    groups=[("Programming & data science","Python · NumPy · Pandas · SciPy · Matplotlib · Seaborn · Plotly · Scikit-learn"),("Analytics & databases","SQL · PostgreSQL · Data Cleaning · Exploratory Data Analysis · Statistical Analysis"),("Business intelligence","Microsoft Excel · Power BI · KPI Reporting · Dashboard Design · Data Visualization"),("Tools & workflow","Jupyter Notebook · VS Code · GitHub · Anaconda · Streamlit")]
    for title,desc in groups: st.markdown(f"<div class='info' style='margin-bottom:14px'><strong>{title}</strong><span>{desc}</span></div>",unsafe_allow_html=True)

elif page=="Contact":
    heading("CONTACT","Let's connect","Interested in my work or have an opportunity to discuss? I'd be happy to connect.")
    a,b=st.columns(2,gap="large")
    with a:
        st.markdown("<div class='info'><strong>Email</strong><span>Reach me for professional opportunities and conversations.</span></div>",unsafe_allow_html=True)
        st.code(EMAIL)
        st.link_button("Send an email ↗",f"mailto:{EMAIL}",use_container_width=True)
    with b:
        st.markdown("<div class='info'><strong>Professional profiles</strong><span>Explore my projects, repositories and professional background.</span></div>",unsafe_allow_html=True)
        st.link_button("LinkedIn ↗",LINKEDIN,use_container_width=True)
        st.link_button("GitHub ↗",GITHUB,use_container_width=True)
    st.info("To add your resume, place Margi_Shah_Resume.pdf beside app.py and add a Streamlit download_button.")

st.write("")
st.markdown("<div class='footer'>MARGI SHAH · DATA & BI PORTFOLIO · 2026</div>",unsafe_allow_html=True)
