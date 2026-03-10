import streamlit as st
import time
import random
from datetime import datetime

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Bhupendra | Data Scientist",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=Syne:wght@400;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

/* ── Reset & Base ── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [data-testid="stAppViewContainer"] {
    background: #05070f !important;
    color: #e8eaf0 !important;
}

[data-testid="stAppViewContainer"] {
    background: radial-gradient(ellipse 80% 60% at 50% -10%, #0d2a4a 0%, #05070f 60%) !important;
}

/* hide streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stToolbar"] { display: none; }

/* ── Typography ── */
h1, h2, h3, h4, h5, h6 {
    font-family: 'Syne', sans-serif !important;
}
p, span, div, label {
    font-family: 'Space Grotesk', sans-serif !important;
}

/* ── Hero greeting ── */
.hero-section {
    text-align: center;
    padding: 60px 20px 40px;
    position: relative;
}
.greeting-badge {
    display: inline-block;
    background: linear-gradient(135deg, rgba(0,212,255,0.12), rgba(0,150,255,0.08));
    border: 1px solid rgba(0,212,255,0.25);
    border-radius: 50px;
    padding: 6px 20px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 13px;
    color: #00d4ff;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 24px;
    animation: pulse-border 2s ease-in-out infinite;
}
@keyframes pulse-border {
    0%, 100% { border-color: rgba(0,212,255,0.25); box-shadow: 0 0 0 0 rgba(0,212,255,0); }
    50% { border-color: rgba(0,212,255,0.6); box-shadow: 0 0 20px rgba(0,212,255,0.15); }
}
.hero-name {
    font-family: 'Syne', sans-serif;
    font-size: clamp(52px, 8vw, 96px);
    font-weight: 800;
    line-height: 1;
    background: linear-gradient(135deg, #ffffff 30%, #00d4ff 70%, #0077ff 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: -2px;
    margin-bottom: 16px;
}
.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 20px;
    font-weight: 400;
    color: #8892a4;
    letter-spacing: 1px;
    margin-bottom: 8px;
}
.hero-title span {
    color: #00d4ff;
    font-weight: 600;
}
.hero-subtitle {
    font-size: 15px;
    color: #4a5568;
    font-family: 'JetBrains Mono', monospace;
}

/* ── Stat cards ── */
.stat-card {
    background: linear-gradient(135deg, rgba(255,255,255,0.04) 0%, rgba(255,255,255,0.01) 100%);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 28px 20px;
    text-align: center;
    position: relative;
    overflow: hidden;
    transition: all 0.3s ease;
}
.stat-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, transparent, var(--accent), transparent);
}
.stat-number {
    font-family: 'Syne', sans-serif;
    font-size: 42px;
    font-weight: 800;
    color: var(--accent);
    line-height: 1;
    display: block;
}
.stat-label {
    font-size: 12px;
    color: #4a5568;
    text-transform: uppercase;
    letter-spacing: 2px;
    margin-top: 8px;
    font-family: 'JetBrains Mono', monospace;
}

/* ── Section headers ── */
.section-header {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 24px;
}
.section-line {
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, rgba(0,212,255,0.4), transparent);
}
.section-title {
    font-family: 'Syne', sans-serif;
    font-size: 22px;
    font-weight: 700;
    color: #ffffff;
    white-space: nowrap;
}

/* ── Skill pills ── */
.skill-container {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
}
.skill-pill {
    background: rgba(0,212,255,0.08);
    border: 1px solid rgba(0,212,255,0.2);
    border-radius: 8px;
    padding: 8px 16px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 13px;
    color: #00d4ff;
    transition: all 0.2s ease;
}
.skill-pill:hover {
    background: rgba(0,212,255,0.15);
    border-color: rgba(0,212,255,0.4);
    transform: translateY(-2px);
}
.skill-pill.orange { color: #ff8c42; background: rgba(255,140,66,0.08); border-color: rgba(255,140,66,0.2); }
.skill-pill.purple { color: #b48eff; background: rgba(180,142,255,0.08); border-color: rgba(180,142,255,0.2); }
.skill-pill.green  { color: #4ade80; background: rgba(74,222,128,0.08); border-color: rgba(74,222,128,0.2); }

/* ── Experience card ── */
.exp-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-left: 3px solid #00d4ff;
    border-radius: 12px;
    padding: 20px 24px;
    margin-bottom: 16px;
    position: relative;
}
.exp-year {
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    color: #4a5568;
    text-transform: uppercase;
    letter-spacing: 2px;
    margin-bottom: 6px;
}
.exp-role {
    font-family: 'Syne', sans-serif;
    font-size: 18px;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 4px;
}
.exp-company {
    color: #00d4ff;
    font-size: 14px;
    font-weight: 500;
    margin-bottom: 10px;
}
.exp-desc {
    color: #6b7280;
    font-size: 14px;
    line-height: 1.6;
}

/* ── Project card ── */
.proj-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 16px;
    padding: 24px;
    height: 100%;
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
}
.proj-card::after {
    content: '';
    position: absolute;
    bottom: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, var(--proj-color), transparent);
}
.proj-icon { font-size: 32px; margin-bottom: 14px; display: block; }
.proj-name {
    font-family: 'Syne', sans-serif;
    font-size: 17px;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 8px;
}
.proj-desc { color: #6b7280; font-size: 13px; line-height: 1.6; }
.proj-tag {
    display: inline-block;
    margin-top: 12px;
    padding: 4px 10px;
    border-radius: 6px;
    font-size: 11px;
    font-family: 'JetBrains Mono', monospace;
    color: var(--proj-color);
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
}

/* ── Terminal block ── */
.terminal {
    background: #0d1117;
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 14px;
    padding: 20px 24px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 13px;
    line-height: 1.8;
}
.terminal-bar {
    display: flex;
    gap: 7px;
    margin-bottom: 18px;
    align-items: center;
}
.dot { width: 12px; height: 12px; border-radius: 50%; }
.dot-r { background: #ff5f57; }
.dot-y { background: #ffbd2e; }
.dot-g { background: #28c840; }
.t-prompt { color: #4ade80; }
.t-cmd { color: #e8eaf0; }
.t-out { color: #6b7280; }
.t-val { color: #00d4ff; }
.t-str { color: #ff8c42; }

/* ── Contact chips ── */
.contact-chip {
    display: inline-flex;
    align-items: center;
    gap: 10px;
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 50px;
    padding: 10px 20px;
    font-size: 14px;
    color: #8892a4;
    margin: 6px;
    transition: all 0.2s;
}
.contact-chip:hover {
    border-color: rgba(0,212,255,0.4);
    color: #00d4ff;
    background: rgba(0,212,255,0.08);
}

/* ── Divider ── */
.divider {
    border: none;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.08), transparent);
    margin: 48px 0;
}

/* ── Streamlit overrides ── */
.stMetric { background: transparent !important; }
[data-testid="metric-container"] {
    background: rgba(255,255,255,0.03) !important;
    border: 1px solid rgba(255,255,255,0.07) !important;
    border-radius: 16px !important;
    padding: 20px !important;
}
[data-testid="stMetricValue"] {
    font-family: 'Syne', sans-serif !important;
    color: #00d4ff !important;
    font-size: 2rem !important;
}
[data-testid="stMetricLabel"] {
    color: #4a5568 !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 11px !important;
    text-transform: uppercase !important;
    letter-spacing: 1px !important;
}
[data-testid="stProgress"] > div > div {
    background: linear-gradient(90deg, #00d4ff, #0077ff) !important;
    border-radius: 10px !important;
}

/* Scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #05070f; }
::-webkit-scrollbar-thumb { background: rgba(0,212,255,0.3); border-radius: 10px; }
</style>
""", unsafe_allow_html=True)


# ── HERO ─────────────────────────────────────────────────────────────────────
hour = datetime.now().hour
greet = "Good morning" if hour < 12 else "Good afternoon" if hour < 18 else "Good evening"

st.markdown(f"""
<div class="hero-section">
    <div class="greeting-badge">✦ {greet} — welcome to my space</div>
    <div class="hero-name">Bhupendra</div>
    <div class="hero-title">Senior <span>Data Scientist</span> &amp; ML Engineer</div>
    <div class="hero-subtitle">// turning data into decisions · 5+ years · Python · ML · AI</div>
</div>
""", unsafe_allow_html=True)


# ── LIVE TICKER ──────────────────────────────────────────────────────────────
placeholder = st.empty()

ticker_phrases = [
    "🔬  Running model inference on 2.4M rows ...",
    "📊  Visualising feature importance scores ...",
    "🤖  Fine-tuning transformer on custom corpus ...",
    "🧮  Computing SHAP values for explainability ...",
    "⚙️  Optimising hyperparameters with Optuna ...",
    "📡  Streaming predictions to production API ...",
    "🏆  Validating cross-validation folds [k=10] ...",
]

with placeholder.container():
    phrase = random.choice(ticker_phrases)
    st.info(phrase)

st.markdown('<hr class="divider">', unsafe_allow_html=True)


# ── STATS ROW ────────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown('<div class="stat-card" style="--accent:#00d4ff"><span class="stat-number">5+</span><div class="stat-label">Years Experience</div></div>', unsafe_allow_html=True)
with c2:
    st.markdown('<div class="stat-card" style="--accent:#4ade80"><span class="stat-number">40+</span><div class="stat-label">ML Models Shipped</div></div>', unsafe_allow_html=True)
with c3:
    st.markdown('<div class="stat-card" style="--accent:#ff8c42"><span class="stat-number">12+</span><div class="stat-label">End-to-end Projects</div></div>', unsafe_allow_html=True)
with c4:
    st.markdown('<div class="stat-card" style="--accent:#b48eff"><span class="stat-number">3B+</span><div class="stat-label">Data Points Processed</div></div>', unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)


# ── ABOUT + TERMINAL ─────────────────────────────────────────────────────────
left, right = st.columns([1.1, 1], gap="large")

with left:
    st.markdown('<div class="section-header"><span class="section-title">👤 About Me</span><div class="section-line"></div></div>', unsafe_allow_html=True)
    st.markdown("""
    <p style="color:#8892a4;font-size:15px;line-height:1.8;margin-bottom:16px">
    Hey! I'm <strong style="color:#ffffff">Bhupendra</strong> — a data scientist with over <strong style="color:#00d4ff">5 years</strong> 
    of hands-on experience building machine learning systems that actually work in the real world, 
    not just in notebooks.
    </p>
    <p style="color:#8892a4;font-size:15px;line-height:1.8;margin-bottom:16px">
    I specialise in end-to-end ML pipelines — from raw data wrangling and feature engineering 
    to model deployment and monitoring in production. My sweet spots are <strong style="color:#ffffff">NLP</strong>, 
    <strong style="color:#ffffff">time-series forecasting</strong>, and <strong style="color:#ffffff">recommendation systems</strong>.
    </p>
    <p style="color:#8892a4;font-size:15px;line-height:1.8">
    When I'm not shipping models, I'm writing about data science, contributing to open-source, 
    or exploring how LLMs can be fine-tuned for domain-specific tasks.
    </p>
    """, unsafe_allow_html=True)

with right:
    st.markdown("""
    <div class="terminal">
        <div class="terminal-bar">
            <div class="dot dot-r"></div>
            <div class="dot dot-y"></div>
            <div class="dot dot-g"></div>
            <span style="color:#4a5568;font-size:12px;margin-left:8px">bhupendra ~ profile.py</span>
        </div>
        <div><span class="t-prompt">❯ </span><span class="t-cmd">python profile.py</span></div>
        <div style="margin-top:10px">
            <span class="t-out">{</span><br>
            &nbsp;&nbsp;<span class="t-str">"name"</span>: <span class="t-val">"Bhupendra"</span>,<br>
            &nbsp;&nbsp;<span class="t-str">"role"</span>: <span class="t-val">"Senior Data Scientist"</span>,<br>
            &nbsp;&nbsp;<span class="t-str">"exp_years"</span>: <span class="t-val">5</span>,<br>
            &nbsp;&nbsp;<span class="t-str">"domain"</span>: [<span class="t-val">"NLP"</span>, <span class="t-val">"CV"</span>, <span class="t-val">"Forecasting"</span>],<br>
            &nbsp;&nbsp;<span class="t-str">"stack"</span>: [<span class="t-val">"Python"</span>, <span class="t-val">"PyTorch"</span>, <span class="t-val">"Spark"</span>],<br>
            &nbsp;&nbsp;<span class="t-str">"open_to"</span>: <span class="t-val">"Exciting problems"</span>,<br>
            &nbsp;&nbsp;<span class="t-str">"coffee_per_day"</span>: <span class="t-val">∞</span><br>
            <span class="t-out">}</span>
        </div>
        <div style="margin-top:12px"><span class="t-prompt">❯ </span><span style="color:#4a5568">_</span></div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)


# ── SKILLS ───────────────────────────────────────────────────────────────────
st.markdown('<div class="section-header"><span class="section-title">⚡ Tech Stack</span><div class="section-line"></div></div>', unsafe_allow_html=True)

sk1, sk2, sk3, sk4 = st.columns(4)
with sk1:
    st.markdown("**<span style='color:#8892a4;font-size:12px;letter-spacing:2px'>LANGUAGES</span>**", unsafe_allow_html=True)
    for s in ["Python", "SQL", "R", "Bash"]:
        st.markdown(f'<span class="skill-pill">{s}</span>', unsafe_allow_html=True)

with sk2:
    st.markdown("**<span style='color:#8892a4;font-size:12px;letter-spacing:2px'>ML / AI</span>**", unsafe_allow_html=True)
    for s in ["PyTorch", "TensorFlow", "scikit-learn", "HuggingFace", "XGBoost"]:
        st.markdown(f'<span class="skill-pill orange">{s}</span>', unsafe_allow_html=True)

with sk3:
    st.markdown("**<span style='color:#8892a4;font-size:12px;letter-spacing:2px'>DATA & MLOps</span>**", unsafe_allow_html=True)
    for s in ["Spark", "Airflow", "MLflow", "Docker", "Kafka"]:
        st.markdown(f'<span class="skill-pill purple">{s}</span>', unsafe_allow_html=True)

with sk4:
    st.markdown("**<span style='color:#8892a4;font-size:12px;letter-spacing:2px'>CLOUD & INFRA</span>**", unsafe_allow_html=True)
    for s in ["AWS", "GCP", "Kubernetes", "Terraform", "FastAPI"]:
        st.markdown(f'<span class="skill-pill green">{s}</span>', unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)


# ── SKILL PROGRESS BARS ───────────────────────────────────────────────────────
st.markdown('<div class="section-header"><span class="section-title">📈 Proficiency</span><div class="section-line"></div></div>', unsafe_allow_html=True)

skills_progress = {
    "Python & ML Libraries": 97,
    "Deep Learning / NLP": 90,
    "Data Engineering & Pipelines": 88,
    "MLOps & Model Deployment": 85,
    "Cloud Platforms (AWS / GCP)": 80,
    "Statistical Analysis & Modelling": 92,
}

p1, p2 = st.columns(2)
items = list(skills_progress.items())
for i, (skill, pct) in enumerate(items):
    col = p1 if i % 2 == 0 else p2
    with col:
        st.markdown(f"<span style='font-size:13px;color:#8892a4;font-family:Space Grotesk'>{skill}</span> <span style='float:right;color:#00d4ff;font-family:JetBrains Mono;font-size:13px'>{pct}%</span>", unsafe_allow_html=True)
        st.progress(pct / 100)
        st.markdown("<div style='margin-bottom:10px'></div>", unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)


# ── EXPERIENCE ───────────────────────────────────────────────────────────────
st.markdown('<div class="section-header"><span class="section-title">💼 Experience</span><div class="section-line"></div></div>', unsafe_allow_html=True)

experiences = [
    {
        "year": "2022 – Present",
        "role": "Senior Data Scientist",
        "company": "FinSight Analytics",
        "desc": "Leading a team of 4 data scientists to build credit-risk models and fraud-detection pipelines. Reduced false-positive rate by 38% using gradient-boosted ensembles and custom SHAP-based explainability dashboards.",
    },
    {
        "year": "2020 – 2022",
        "role": "Data Scientist",
        "company": "RetailAI Labs",
        "desc": "Built a real-time recommendation engine serving 2M+ daily active users, increasing click-through rate by 27%. Designed NLP pipelines for product review sentiment and customer-churn prediction.",
    },
    {
        "year": "2019 – 2020",
        "role": "ML Engineer (Intern → Full-Time)",
        "company": "DataNova Technologies",
        "desc": "Started as an intern and converted full-time. Built ETL pipelines in PySpark for healthcare data, and trained CNN models for medical image classification achieving 94% accuracy.",
    },
]

for exp in experiences:
    st.markdown(f"""
    <div class="exp-card">
        <div class="exp-year">{exp["year"]}</div>
        <div class="exp-role">{exp["role"]}</div>
        <div class="exp-company">@ {exp["company"]}</div>
        <div class="exp-desc">{exp["desc"]}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)


# ── PROJECTS ─────────────────────────────────────────────────────────────────
st.markdown('<div class="section-header"><span class="section-title">🚀 Featured Projects</span><div class="section-line"></div></div>', unsafe_allow_html=True)

projs = [
    {"icon":"🧠","name":"LLM Fine-Tuner","color":"#00d4ff","tag":"NLP · LLM","desc":"Open-source toolkit for fine-tuning LLaMA & Mistral on custom datasets. 1.2k GitHub stars."},
    {"icon":"📈","name":"CryptoOracle","color":"#4ade80","tag":"Time-Series · LSTM","desc":"Multivariate LSTM model for crypto price forecasting with live Streamlit dashboard."},
    {"icon":"🕵️","name":"FraudGuard","color":"#ff8c42","tag":"Anomaly Detection","desc":"Real-time fraud detection using graph neural networks on transaction data. F1 = 0.97."},
    {"icon":"💬","name":"DocChat","color":"#b48eff","tag":"RAG · LangChain","desc":"RAG-based chatbot that lets you chat with any PDF using LangChain and FAISS."},
]

cols = st.columns(4, gap="medium")
for col, p in zip(cols, projs):
    with col:
        st.markdown(f"""
        <div class="proj-card" style="--proj-color:{p['color']}">
            <span class="proj-icon">{p['icon']}</span>
            <div class="proj-name">{p['name']}</div>
            <div class="proj-desc">{p['desc']}</div>
            <span class="proj-tag">{p['tag']}</span>
        </div>
        """, unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)


# ── EDUCATION ────────────────────────────────────────────────────────────────
st.markdown('<div class="section-header"><span class="section-title">🎓 Education</span><div class="section-line"></div></div>', unsafe_allow_html=True)

e1, e2 = st.columns(2, gap="large")
with e1:
    st.markdown("""
    <div class="exp-card" style="border-left-color:#b48eff">
        <div class="exp-year">2017 – 2019</div>
        <div class="exp-role">M.Sc. Data Science &amp; AI</div>
        <div class="exp-company" style="color:#b48eff">@ IIT Delhi</div>
        <div class="exp-desc">Thesis on "Efficient Transformers for Low-Resource NLP". CGPA: 9.1/10. Research published in ACL 2019.</div>
    </div>
    """, unsafe_allow_html=True)
with e2:
    st.markdown("""
    <div class="exp-card" style="border-left-color:#4ade80">
        <div class="exp-year">2013 – 2017</div>
        <div class="exp-role">B.Tech. Computer Science</div>
        <div class="exp-company" style="color:#4ade80">@ NIT Trichy</div>
        <div class="exp-desc">Specialisation in Data Structures, Algorithms, and Probability Theory. Graduated with Honours. CGPA: 8.8/10.</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)


# ── CONTACT ──────────────────────────────────────────────────────────────────
st.markdown('<div class="section-header"><span class="section-title">📬 Let\'s Connect</span><div class="section-line"></div></div>', unsafe_allow_html=True)
st.markdown("""
<div style="text-align:center;padding:20px 0 40px">
    <p style="color:#4a5568;font-size:14px;margin-bottom:24px;font-family:Space Grotesk">
        Open to interesting roles, collaborations, and conversations about data.
    </p>
    <span class="contact-chip">✉️&nbsp; bhupendra@datasci.io</span>
    <span class="contact-chip">🐦&nbsp; @bhupendra_ds</span>
    <span class="contact-chip">💼&nbsp; linkedin.com/in/bhupendra</span>
    <span class="contact-chip">🐙&nbsp; github.com/bhupendra-ds</span>
    <br><br>
    <p style="color:#2d3748;font-size:12px;font-family:JetBrains Mono">
        Built with ❤️ using Streamlit · Bhupendra © 2025
    </p>
</div>
""", unsafe_allow_html=True)
