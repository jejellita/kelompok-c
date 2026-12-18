#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-21 09:22
# Distributed under terms of the MIT license.

"""
Page 4: Profile
"""

import streamlit as st
import pandas as pd
import textwrap
import base64
import os
# ==========================================
# SALESINSIGHT - PAGE 4
# ABOUT & TEAM PROFILE
# OCEAN BLUE LUXURY THEME
# ==========================================


def render_html(html: str):
    st.markdown(textwrap.dedent(html).strip(), unsafe_allow_html=True)


# ==========================================
# CUSTOM CSS
# ==========================================

render_html("""
<style>

/* GLOBAL BACKGROUND */

.stApp {
    background:
        radial-gradient(circle at 90% 5%,
        rgba(107,177,255,0.16), transparent 25%),
        linear-gradient(135deg,#F5FAFF,#EDF5FF,#FFFFFF);
    color: #17345C;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* HERO */

.profile-hero {
    position: relative;
    overflow: hidden;
    padding: 42px 40px;
    border-radius: 26px;
    margin-bottom: 32px;
    background:
        radial-gradient(circle at 85% 15%,
        rgba(255,255,255,0.42),transparent 24%),
        linear-gradient(115deg,#12345F,#1764AE,#72B9F2);
    border: 1px solid rgba(255,255,255,0.8);
    box-shadow:
        0 15px 35px rgba(37,105,175,0.2),
        inset 0 1px 3px rgba(255,255,255,0.6);
}

.profile-hero::after {
    content: "✧";
    position: absolute;
    right: 8%;
    top: 2%;
    font-size: 125px;
    color: rgba(255,255,255,0.32);
    text-shadow: 0 0 30px white;
}

.profile-label {
    color: #D7ECFF;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
}

.profile-hero h1 {
    color: #FFFFFF !important;
    font-size: 43px !important;
    font-weight: 850 !important;
    margin: 13px 0 !important;
    text-shadow: 0 3px 15px rgba(255,255,255,0.2);
}

.profile-hero p {
    color: #EAF5FF !important;
    font-size: 15px;
    line-height: 1.8;
    max-width: 700px;
}

.profile-tag {
    display: inline-block;
    margin-top: 12px;
    padding: 8px 17px;
    border-radius: 30px;
    background: linear-gradient(135deg,#FFF9E8,#E8D19B);
    color: #24466C;
    font-size: 11px;
    font-weight: 800;
    box-shadow: 0 4px 15px rgba(255,255,255,0.2);
}

/* SECTION TITLE */

.section-heading {
    color: #173B67;
    font-size: 23px;
    font-weight: 850;
    margin: 33px 0 17px 0;
}

.section-caption {
    color: #8197B1;
    font-size: 13px;
    margin-top: -10px;
    margin-bottom: 20px;
}

/* ABOUT CARD */

.about-card {
    background: rgba(255,255,255,0.91);
    border: 1px solid white;
    border-radius: 21px;
    padding: 26px;
    min-height: 205px;
    box-shadow: 0 8px 25px rgba(41,91,145,0.08);
}

.about-icon {
    font-size: 30px;
    margin-bottom: 13px;
}

.about-title {
    color: #17416F;
    font-size: 18px;
    font-weight: 800;
    margin-bottom: 10px;
}

.about-text {
    color: #7189A5;
    font-size: 13px;
    line-height: 1.8;
}

/* MEMBER CARDS */

.member-card {
    background: linear-gradient(
        145deg,
        rgba(255,255,255,0.98),
        rgba(236,246,255,0.95)
    );
    border: 1px solid white;
    border-radius: 22px;
    padding: 25px 20px;
    text-align: center;
    min-height: 205px;
    box-shadow: 0 9px 25px rgba(41,91,145,0.09);
    transition: all 0.25s ease;
}

.member-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 15px 30px rgba(41,91,145,0.15);
}

.member-avatar {
    width: 67px;
    height: 67px;
    border-radius: 50%;
    margin: 0 auto 14px auto;
    display: flex;
    justify-content: center;
    align-items: center;
    background: linear-gradient(135deg,#287FCB,#83C9F5);
    color: white;
    font-size: 23px;
    font-weight: 850;
    box-shadow:
        0 5px 15px rgba(49,140,231,0.25),
        inset 0 1px 3px rgba(255,255,255,0.6);
}

.member-name {
    color: #173B67;
    font-size: 17px;
    font-weight: 850;
}

.member-role {
    color: #8197B1;
    font-size: 12px;
    margin-top: 6px;
}

/* TECH CARDS */

.tech-card {
    background: rgba(255,255,255,0.92);
    border: 1px solid white;
    border-radius: 17px;
    padding: 19px 12px;
    text-align: center;
    box-shadow: 0 7px 20px rgba(41,91,145,0.07);
    min-height: 110px;
}

.tech-icon {
    font-size: 28px;
    margin-bottom: 8px;
}

.tech-name {
    color: #17416F;
    font-size: 14px;
    font-weight: 800;
}

.tech-desc {
    color: #91A2B7;
    font-size: 11px;
    margin-top: 5px;
}

/* DATASET PANEL */

.dataset-panel {
    background: linear-gradient(115deg,#FFFFFF,#E8F4FF);
    border: 1px solid white;
    border-radius: 21px;
    padding: 25px;
    box-shadow: 0 8px 24px rgba(41,91,145,0.08);
}

.dataset-title {
    color: #17416F;
    font-size: 19px;
    font-weight: 850;
    margin-bottom: 10px;
}

.dataset-text {
    color: #7189A5;
    font-size: 13px;
    line-height: 1.8;
}

/* OBJECTIVE */

.objective-box {
    background: linear-gradient(115deg,#173B67,#287FCB);
    border: 1px solid rgba(255,255,255,0.5);
    border-radius: 22px;
    padding: 27px;
    box-shadow: 0 12px 28px rgba(37,105,175,0.17);
}

.objective-box h3 {
    color: white !important;
    font-size: 20px;
}

.objective-box p {
    color: #EAF5FF !important;
    font-size: 13px;
    line-height: 1.9;
}

/* FOOTER */

.profile-footer {
    text-align: center;
    color: #8BA1BA;
    font-size: 12px;
    padding: 22px 10px;
    border-top: 1px solid #DDEAF7;
    margin-top: 30px;
}

</style>
""")


# ==========================================
# HERO SECTION
# ==========================================

render_html("""
<div class="profile-hero">
<div class="profile-label">✦ ABOUT OUR PROJECT</div>
<h1>About SalesInsight</h1>
<p>
Meet the team behind SalesInsight and discover
the technology, dataset, and purpose behind
our Business Intelligence application.
</p>
<div class="profile-tag">✧ BUSINESS INTELLIGENCE PROJECT</div>
</div>
""")


# ==========================================
# ABOUT SALESINSIGHT
# ==========================================

render_html('<div class="section-heading">✦ Discover SalesInsight</div>')

render_html("""
<div class="section-caption">
Understanding the purpose behind our analytics platform.
</div>
""")

about1, about2 = st.columns(2)

with about1:
    render_html("""
    <div class="about-card">
    <div class="about-icon">💎</div>
    <div class="about-title">What is SalesInsight?</div>
    <div class="about-text">
    SalesInsight is a Business Intelligence application
    designed to analyze retail sales data through
    interactive dashboards, data visualization,
    and key performance indicators (KPIs).
    The application transforms raw data into
    meaningful business information.
    </div>
    </div>
    """)

with about2:
    render_html("""
    <div class="about-card">
    <div class="about-icon">🎯</div>
    <div class="about-title">Our Purpose</div>
    <div class="about-text">
    This project aims to explore sales performance,
    understand product categories, identify sales
    trends, and evaluate business profitability.
    The insights can help users understand
    business conditions and support data-driven
    decision-making.
    </div>
    </div>
    """)


# ==========================================
# PROJECT OBJECTIVES
# ==========================================

render_html('<div class="section-heading">✦ Project Objectives</div>')

obj1, obj2, obj3 = st.columns(3)

objectives = [
    {
        "icon": "📊",
        "title": "Analyze Sales",
        "desc": "Understand sales performance and identify monthly sales trends."
    },
    {
        "icon": "💰",
        "title": "Evaluate Profit",
        "desc": "Explore profitability across products and business categories."
    },
    {
        "icon": "🔎",
        "title": "Discover Insights",
        "desc": "Present useful information through interactive visualizations."
    }
]

for col, item in zip([obj1, obj2, obj3], objectives):
    with col:
        render_html(f"""
        <div class="about-card">
        <div class="about-icon">{item['icon']}</div>
        <div class="about-title">{item['title']}</div>
        <div class="about-text">{item['desc']}</div>
        </div>
        """)


# ==========================================
# DATASET INFORMATION
# ==========================================

render_html('<div class="section-heading">✦ Dataset Information</div>')

try:
    @st.cache_data
    def load_dataset():
        return pd.read_csv(
            "Sample - Superstore.csv",
            encoding="latin1"
        )

    dataset = load_dataset()

    rows = dataset.shape[0]
    columns = dataset.shape[1]
    categories = dataset["Category"].nunique() if "Category" in dataset.columns else 0
    regions = dataset["Region"].nunique() if "Region" in dataset.columns else 0

    d1, d2, d3, d4 = st.columns(4)

    d1.metric("📄 Total Records", f"{rows:,}")
    d2.metric("▦ Total Columns", f"{columns:,}")
    d3.metric("📦 Product Categories", f"{categories:,}")
    d4.metric("🌍 Sales Regions", f"{regions:,}")

    render_html("""
    <div class="dataset-panel">
    <div class="dataset-title">📁 Sample Superstore Dataset</div>
    <div class="dataset-text">
    The Sample Superstore dataset contains retail
    transaction information, including order dates,
    product categories, customer segments, sales,
    profit, quantity, and geographical information.
    <br><br>
    This dataset is used as the main data source
    for the SalesInsight application.
    <br><br>
    <strong>Data Source:</strong> <a href="https://ejournal.up45.ac.id/index.php/Jurnal_ENGINE" target="_blank" rel="noopener noreferrer">Jurnal ENGINE — E-Journal UP45 (Buka Data &amp; Referensi)</a>
    </div>
    </div>
    """)

    st.link_button("Buka Data Jurnal ENGINE", "https://ejournal.up45.ac.id/index.php/Jurnal_ENGINE")

except FileNotFoundError:
    st.warning(
        "Dataset Sample - Superstore.csv tidak ditemukan. "
        "Informasi statistik dataset belum dapat ditampilkan."
    )


# ==========================================
# TECHNOLOGY STACK
# ==========================================

render_html('<div class="section-heading">✦ Technology & Tools</div>')

render_html("""
<div class="section-caption">
Technologies used to develop the SalesInsight application.
</div>
""")

techs = [
    {"icon": "🐍", "name": "Python", "desc": "Programming Language"},
    {"icon": "🎈", "name": "Streamlit", "desc": "Web Application"},
    {"icon": "🐼", "name": "Pandas", "desc": "Data Processing"},
    {"icon": "📈", "name": "Plotly", "desc": "Data Visualization"},
    {"icon": "📓", "name": "JupyterLab", "desc": "Development Environment"},
    {"icon": "🐙", "name": "GitHub", "desc": "Version Control & Collaboration"}
]

tech_cols = st.columns(3)

for i, tech in enumerate(techs):
    with tech_cols[i % 3]:
        render_html(f"""
        <div class="tech-card">
        <div class="tech-icon">{tech['icon']}</div>
        <div class="tech-name">{tech['name']}</div>
        <div class="tech-desc">{tech['desc']}</div>
        </div>
        """)


# ==========================================
# TEAM PROFILE
# ==========================================

render_html('<div class="section-heading">✦ Meet Our Team</div>')

render_html("""
<div class="section-caption">
The four members collaborating on the SalesInsight project.
</div>
""")

def get_image_base64(path):
    if path and os.path.exists(path):
        with open(path, "rb") as f:
            data = f.read()
        ext = os.path.splitext(path)[1].lower().replace(".", "")
        if ext == "jpg":
            ext = "jpeg"
        b64 = base64.b64encode(data).decode()
        return f"data:image/{ext};base64,{b64}"
    return None

members = [
    {"initial": "J", "name": "Jelita", "role": "Team Member", "photo": "images/image - jelita.jpeg"},
    {"initial": "I", "name": "Intan", "role": "Team Member", "photo": "images/image - intan.jpeg"},
    {"initial": "L", "name": "Lauren", "role": "Team Member", "photo": "images/image - lauren.jpeg"},
    {"initial": "D", "name": "Dewi", "role": "Team Member", "photo": "images/image - dewi.jpeg"},
]

member_cols = st.columns(4)

for col, member in zip(member_cols, members):
    with col:
        img_src = get_image_base64(member["photo"])
        if img_src:
            avatar_html = f'<img src="{img_src}" alt="{member["name"]}">'
        else:
            avatar_html = member["initial"]

        render_html(f"""
        <div class="member-card">
        <div class="member-avatar">{avatar_html}</div>
        <div class="member-name">{member['name']}</div>
        <div class="member-role">{member['role']}</div>
        </div>
        """)
render_html("""
<style>
.member-avatar img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center top;
    border-radius: 50%;
    display: block;
}
</style>
""")

# ==========================================
# PROJECT STATEMENT
# ==========================================

render_html('<div class="section-heading">✦ Our Project</div>')

render_html("""
<div class="objective-box">
<h3>Turning Data Into Insights ✨</h3>
<p>
SalesInsight is developed as part of a Big Data
Practicum project. Through data processing,
visualization, and business analytics, this project
demonstrates how retail transaction data can be
transformed into valuable information.
<br><br>
Our goal is to create an informative and interactive
application that makes sales data easier to understand.
</p>
</div>
""")


# ==========================================
# FOOTER
# ==========================================

render_html("""
<div class="profile-footer">
✦ SalesInsight | Business Intelligence Platform
<br><br>
Developed with Python, Streamlit & Data Analytics
</div>
""")