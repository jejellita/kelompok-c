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

# ==========================================
# SINGLE LUXURY FLOATING DIAMOND
# ==========================================

st.sidebar.markdown("""
<style>

.diamond-area {
    width: 100%;
    height: 330px;
    display: flex;
    justify-content: center;
    align-items: center;
    margin-top: 25px;
    pointer-events: none;
}

.diamond-single {
    font-size: 180px;
    line-height: 1;

    animation:
        diamondFloat 3.5s ease-in-out infinite,
        diamondGlow 2.5s ease-in-out infinite alternate;

    filter:
        drop-shadow(0 0 15px #65DFFF)
        drop-shadow(0 0 35px #168BCE)
        drop-shadow(0 0 55px #A8EAFF);
}

@keyframes diamondFloat {
    0%, 100% {
        transform: translateY(0) rotate(0deg);
    }
    50% {
        transform: translateY(-25px) rotate(12deg);
    }
}

@keyframes diamondGlow {
    from {
        filter: drop-shadow(0 0 12px #65DFFF);
    }
    to {
        filter:
            drop-shadow(0 0 25px #FFFFFF)
            drop-shadow(0 0 50px #35BFFF);
    }
}

</style>

<div class="diamond-area">
    <div class="diamond-single">💎</div>
</div>
""", unsafe_allow_html=True)

pg.run()

