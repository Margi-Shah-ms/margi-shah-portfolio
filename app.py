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
    }

    .hero-sub {
        font-size: 1.05rem;
        line-height: 1.65;
        color: #D1D5DB;
        max-width: 820px;
        margin-bottom: 0;
    }

    .section-card {
        background-color: #161A23;
        border: 1px solid #262C3A;
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1.1rem;
        transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
    }

    .section-card:hover {
        transform: translateY(-3px);
        border-color: #3B82F6;
        box-shadow: 0 12px 24px rgba(0, 0, 0, 0.28);
    }

    .proj-domain {
        font-size: 0.78rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: #6EE7B7;
        margin-bottom: 0.35rem;
    }

    .proj-title {
        font-size: 1.3rem;
        font-weight: 700;
        color: #F9FAFB;
        margin: 0 0 0.6rem 0;
    }

    .proj-desc {
        color: #CBD5E1;
        font-size: 0.96rem;
        line-height: 1.6;
        margin-bottom: 0.8rem;
    }

    .badge {
        display: inline-block;
        padding: 0.3rem 0.72rem;
        margin: 0.22rem 0.25rem 0.22rem 0;
        font-size: 0.83rem;
        font-weight: 600;
        border-radius: 8px;
        background-color: #1F2533;
        color: #E2E8F0;
        border: 1px solid #334155;
    }

    .badge-accent {
        display: inline-block;
        padding: 0.25rem 0.65rem;
        margin: 0.2rem 0.25rem 0.2rem 0;
        font-size: 0.78rem;
        font-weight: 600;
        border-radius: 999px;
        background-color: rgba(16, 185, 129, 0.14);
        color: #6EE7B7;
        border: 1px solid rgba(16, 185, 129, 0.32);
    }
    </style>
""", unsafe_allow_html=True)

def render_badges(skill_list, accent=False):
    cls = "badge-accent" if accent else "badge"
    html = "".join([f"<span class='{cls}'>{item}</span>" for item in skill_list])
    st.markdown(html, unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### ✨ Margi Shah")
    st.caption("BSc Data Science Graduate • Aspiring Data Analyst")
    st.markdown("📍 India")
    st.markdown("🟢 **Available for Roles & Internships**")
    st.divider()

    st.markdown("#### 🔗 Quick Links")
    st.markdown("💼 [LinkedIn](https://www.linkedin.com/in/margi-shah-18843833b/)")
    st.markdown("💻 [GitHub](https://github.com/Margi-Shah-ms)")
    st.markdown("🚀 [Streamlit Profile](https://share.streamlit.io/user/margi-shah-ms)")
    st.markdown("📧 [shahmargi881@gmail.com](mailto:shahmargi881@gmail.com)")
    st.divider()

    st.info("Turning raw datasets into clear KPIs, visual stories, and smart business decisions.")

st.markdown("""
    <div class="hero-box">
        <div class="role-pill">🎓 BSc Data Science Graduate • Aspiring Data Analyst</div>
        <h1 class="hero-title">Hi, I'm Margi Shah</h1>
        <p class="hero-sub">
            I love digging into messy data, spotting hidden trends, and turning numbers into practical
            insights. Focused on <strong>Data Analytics, Business Intelligence, and Data Visualization</strong>
            using Python, SQL, Power BI, and Excel.
        </p>
    </div>
""", unsafe_allow_html=True)

m1, m2, m3, m4 = st.columns(4)
m1.metric("Domain Focus", "Data & BI Analytics")
m2.metric("Primary Tools", "Python • SQL • Power
