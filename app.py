#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:29
# Distributed under terms of the MIT license.

"""
Template source code tugas kelompok ELA6105
"""

import streamlit as st

st.set_page_config (
    page_title="SalesInsight | Business Intelligence",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# FLOATING ROTATING DIAMOND ICON
# ==========================================

st.markdown("""
<style>

/* Rotating diamond */
.diamond-logo {
    position: fixed;
    top: 155px;
    left: 35px;
    z-index: 999999;

    font-size: 48px;

    animation: diamondRotate 8s linear infinite,
               diamondGlow 3s ease-in-out infinite alternate;

    filter: drop-shadow(0 0 8px #55CFFF);
    pointer-events: none;
}

/* Rotation */
@keyframes diamondRotate {
    from {
        transform: rotate(0deg);
    }
    to {
        transform: rotate(360deg);
    }
}

/* Shining effect */
@keyframes diamondGlow {
    from {
        filter: drop-shadow(0 0 5px #8EDFFF);
    }
    to {
        filter: drop-shadow(0 0 20px #168BCE)
                drop-shadow(0 0 30px #B8E9FF);
    }
}

</style>

<div class="diamond-logo">💎</div>
""", unsafe_allow_html=True)

st.title("💎 SalesInsight")
st.subheader("Business Intelligence Dashboard")

st.markdown("""
Welcome to SalesInsight!

An interactive dashboard designed to help users
explore, analyze, and visualize sales data.
""")

st.divider()

st.subheader("About SalesInsight")
st.write("""
SalesInsight is a Streamlit-based application
that provides interactive features for exploring
sales datasets and presenting data insights
through informative visualizations.
""")

pages = [
    st.Page("page1.py", title="Home", icon="🏠"),
    st.Page("page2.py", title="Data", icon="📁"),
    st.Page("page3.py", title="Visualization", icon="📊"),
    st.Page("page4.py", title="Profile", icon="👤")
]

pg = st.navigation (
    pages,
    position = 'sidebar',
    expanded = True
)

pg.run()
