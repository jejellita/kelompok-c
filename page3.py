#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:36
# Distributed under terms of the MIT license.

"""

"""


import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# SALESINSIGHT - PAGE 3
# OCEAN BLUE LUXURY GLITTER EDITION
# ==========================================

BLUE = "#318CE7"
NAVY = "#173B67"
PURPLE = "#987BE8"
TEAL = "#35BDB5"
GOLD = "#EFB66E"

PALETTE = [BLUE, PURPLE, TEAL, GOLD]

# ==========================================
# PREMIUM CSS DESIGN
# ==========================================

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(circle at 90% 5%,
        rgba(107,177,255,.20), transparent 27%),
        radial-gradient(circle at 5% 45%,
        rgba(181,218,255,.18), transparent 25%),
        linear-gradient(135deg,#F5FAFF,#EDF5FF,#FFFFFF);
    color: #17345C;
}

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* HERO */

.visual-hero {
    position: relative;
    isolation: isolate;
    overflow: hidden;
    padding: 40px;
    border-radius: 27px;
    margin-bottom: 30px;
    background:
        radial-gradient(circle at 85% 15%,
        rgba(255,255,255,.38), transparent 25%),
        linear-gradient(115deg,#102F59,#1764AE,#76BDF5);
    border: 1px solid rgba(255,255,255,.8);
    box-shadow:
        0 16px 40px rgba(37,105,175,.22),
        inset 0 1px 3px rgba(255,255,255,.7);
}

.visual-hero h1 {
    color: white !important;
    font-size: 42px !important;
    font-weight: 850 !important;
    margin: 12px 0 !important;
    text-shadow: 0 0 18px rgba(255,255,255,.35);
}

.visual-hero p {
    color: #EAF5FF !important;
    font-size: 14px;
    line-height: 1.8;
}

.visual-label {
    color: #D7ECFF;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
}

.visual-tag {
    display: inline-block;
    margin-top: 14px;
    padding: 8px 17px;
    border-radius: 30px;
    background: linear-gradient(135deg,#FFFDF5,#E8D19B);
    color: #24466C;
    font-size: 11px;
    font-weight: 800;
    box-shadow: 0 0 18px rgba(255,255,255,.3);
}

/* MOVING LIGHT */

.visual-hero::before {
    content: "";
    position: absolute;
    top: -100%;
    left: -80%;
    width: 45%;
    height: 300%;
    background: linear-gradient(
        90deg,
        transparent,
        rgba(255,255,255,.10),
        rgba(255,255,255,.65),
        rgba(255,255,255,.10),
        transparent
    );
    transform: rotate(25deg);
    animation: luxuryShine 6s ease-in-out infinite;
    pointer-events: none;
    z-index: -1;
}

@keyframes luxuryShine {
    0% { left: -80%; }
    45%,100% { left: 150%; }
}

/* SPARKLING STARS */

.visual-hero::after {
    content: "✦   ✧       ✨     ✦     ✧";
    white-space: pre;
    position: absolute;
    right: 10px;
    top: 10px;
    width: 42%;
    color: rgba(255,255,255,.9);
    font-size: 23px;
    letter-spacing: 8px;
    line-height: 65px;
    text-shadow:
        0 0 5px white,
        0 0 13px #BDE5FF,
        0 0 25px white;
    animation: twinkle 2.5s ease-in-out infinite alternate;
    pointer-events: none;
    z-index: -1;
}

@keyframes twinkle {
    from { opacity: .25; filter: brightness(.8); }
    to { opacity: 1; filter: brightness(1.6); }
}

/* SECTION HEADINGS */

.section-heading {
    color: #173B67;
    font-size: 23px;
    font-weight: 850;
    margin: 30px 0 8px;
}

.section-caption {
    color: #8197B1;
    font-size: 13px;
    margin-bottom: 18px;
}

/* FILTERS */

div[data-testid="stSelectbox"],
div[data-testid="stMultiSelect"] {
    background: rgba(255,255,255,.8);
    border-radius: 13px;
}

/* KPI */

div[data-testid="stMetric"] {
    position: relative;
    overflow: hidden;
    background: rgba(255,255,255,.88);
    backdrop-filter: blur(15px);
    border: 1px solid white;
    border-radius: 19px;
    padding: 18px;
    box-shadow: 0 8px 25px rgba(41,91,145,.09);
    transition: all .35s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-6px);
    box-shadow:
        0 12px 30px rgba(49,140,231,.18),
        0 0 20px rgba(122,190,255,.3);
}

div[data-testid="stMetricValue"] {
    color: #287AC5;
    font-weight: 850;
    text-shadow: 0 0 10px rgba(49,140,231,.2);
}

/* CHART CARDS */

div[data-testid="stPlotlyChart"] {
    background: rgba(255,255,255,.91);
    border: 1px solid rgba(255,255,255,.95);
    border-radius: 20px;
    padding: 9px;
    box-shadow: 0 8px 25px rgba(41,91,145,.08);
    transition: all .3s ease;
}

div[data-testid="stPlotlyChart"]:hover {
    box-shadow:
        0 12px 32px rgba(49,140,231,.16),
        0 0 18px rgba(137,196,255,.25);
}

/* INSIGHT */

.insight-box {
    position: relative;
    overflow: hidden;
    background: linear-gradient(115deg,#FFFFFF,#E8F4FF);
    border: 1px solid white;
    border-radius: 20px;
    padding: 25px;
    box-shadow:
        0 10px 30px rgba(49,140,231,.10),
        inset 0 1px 5px rgba(255,255,255,.9);
}

.insight-box h4 {
    color: #17416F;
}

.insight-box p {
    color: #7189A5;
    font-size: 14px;
    line-height: 2;
}

.insight-box::after {
    content: "";
    position: absolute;
    top: 0;
    left: -100%;
    width: 50%;
    height: 100%;
    background: linear-gradient(
        90deg,
        transparent,
        rgba(255,255,255,.7),
        transparent
    );
    transform: skewX(-20deg);
    animation: cardShine 7s ease-in-out infinite;
    pointer-events: none;
}

@keyframes cardShine {
    0%,55% { left: -100%; }
    100% { left: 150%; }
}

/* FOOTER */

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# LOAD DATA
# ==========================================

@st.cache_data
def load_data():
    return pd.read_csv(
        "Sample - Superstore.csv",
        encoding="latin1"
    )


try:

    df = load_data()

    required = [
        "Sales", "Profit", "Quantity",
        "Order ID", "Order Date",
        "Category", "Region"
    ]

    missing = [c for c in required if c not in df.columns]

    if missing:
        st.error(f"Kolom tidak ditemukan: {missing}")
        st.stop()

    for col in ["Sales", "Profit", "Quantity"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["Order Date"] = pd.to_datetime(
        df["Order Date"], errors="coerce"
    )

    df = df.dropna(
        subset=["Sales", "Profit", "Quantity", "Order Date"]
    )

    df["Year"] = df["Order Date"].dt.year
    df["Month"] = df["Order Date"].dt.month

    # ======================================
    # HERO HEADER
    # ======================================

    st.markdown("""
    <div class="visual-hero">
        <div class="visual-label">
            ✦ ✧ SALESINSIGHT ANALYTICS CENTER ✧ ✦
        </div>
        <h1>✧ Data Visualization ✧</h1>
        <p>
            Discover trends, explore performance,
            and illuminate your business decisions
            through interactive analytics.
        </p>
        <div class="visual-tag">
            ✨ OCEAN BLUE LUXURY EDITION
        </div>
    </div>
    """, unsafe_allow_html=True)


    # ======================================
    # FILTERS
    # ======================================

    st.markdown(
        '<div class="section-heading">⚙️ Analytics Filters</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-caption">'
        'Customize your analysis using the filters below.'
        '</div>',
        unsafe_allow_html=True
    )

    years = sorted(df["Year"].dropna().unique().tolist())
    categories = sorted(df["Category"].dropna().unique().tolist())
    regions = sorted(df["Region"].dropna().unique().tolist())

    f1, f2, f3 = st.columns(3)

    with f1:
        year = st.selectbox(
            "📅 Select Year",
            ["All Years"] + years,
            key="p3_year"
        )

    with f2:
        category = st.multiselect(
            "📦 Select Category",
            categories,
            default=categories,
            key="p3_category"
        )

    with f3:
        region = st.multiselect(
            "🌍 Select Region",
            regions,
            default=regions,
            key="p3_region"
        )

    filtered = df.copy()

    if year != "All Years":
        filtered = filtered[filtered["Year"] == year]

    filtered = filtered[
        filtered["Category"].isin(category)
        & filtered["Region"].isin(region)
    ]

    if filtered.empty:
        st.warning("Tidak ada data. Silakan ubah filter.")
        st.stop()


    # ======================================
    # PERFORMANCE KPI
    # ======================================

    st.markdown(
        '<div class="section-heading">✦ Performance Overview</div>',
        unsafe_allow_html=True
    )

    total_sales = filtered["Sales"].sum()
    total_profit = filtered["Profit"].sum()
    total_orders = filtered["Order ID"].nunique()
    total_quantity = filtered["Quantity"].sum()

    k1, k2, k3, k4 = st.columns(4)

    k1.metric("💎 Total Sales", f"${total_sales:,.2f}")
    k2.metric("✨ Total Profit", f"${total_profit:,.2f}")
    k3.metric("🛍️ Total Orders", f"{total_orders:,}")
    k4.metric("📦 Quantity Sold", f"{total_quantity:,.0f}")


    # ======================================
    # COMMON CHART STYLE
    # ======================================

    common = dict(
        paper_bgcolor="rgba(255,255,255,0)",
        plot_bgcolor="rgba(255,255,255,0)",
        font=dict(family="Arial", color="#59718E"),
        margin=dict(l=20, r=20, t=35, b=20),
        hoverlabel=dict(
            bgcolor=NAVY,
            font_color="white"
        )
    )


    # ======================================
    # MONTHLY SALES TREND
    # ======================================

    st.markdown(
        '<div class="section-heading">📈 Sales Performance Trend</div>',
        unsafe_allow_html=True
    )

    monthly = (
        filtered.groupby("Month")["Sales"]
        .sum()
        .reset_index()
    )

    monthly["Month Name"] = monthly["Month"].apply(
        lambda m: pd.Timestamp(
            year=2020, month=int(m), day=1
        ).strftime("%b")
    )

    fig1 = px.area(
        monthly,
        x="Month Name",
        y="Sales",
        markers=True,
        color_discrete_sequence=[BLUE]
    )

    fig1.update_traces(
        line=dict(width=3, color=BLUE),
        fillcolor="rgba(49,140,231,.17)",
        marker=dict(size=8),
        hovertemplate="<b>%{x}</b><br>Sales: $%{y:,.2f}<extra></extra>"
    )

    fig1.update_layout(
        **common,
        height=380,
        xaxis_title=None,
        yaxis_title="Sales ($)",
        showlegend=False
    )

    fig1.update_xaxes(showgrid=False)
    fig1.update_yaxes(gridcolor="#EAF1F9")

    st.plotly_chart(fig1, use_container_width=True)


    # ======================================
    # CATEGORY & REGION
    # ======================================

    st.markdown(
        '<div class="section-heading">✦ Category & Regional Analysis</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns(2)

    with left:

        st.markdown("#### 🍩 Sales by Category")

        cat_data = (
            filtered.groupby("Category")["Sales"]
            .sum()
            .reset_index()
        )

        fig2 = px.pie(
            cat_data,
            names="Category",
            values="Sales",
            hole=.65,
            color_discrete_sequence=PALETTE
        )

        fig2.update_traces(
            textposition="inside",
            textinfo="percent",
            marker=dict(line=dict(color="white", width=4)),
            hovertemplate="<b>%{label}</b><br>$%{value:,.2f}<extra></extra>"
        )

        fig2.update_layout(
            **common,
            height=370,
            legend=dict(
                orientation="h",
                y=-.12,
                x=.5,
                xanchor="center"
            )
        )

        st.plotly_chart(fig2, use_container_width=True)

    with right:

        st.markdown("#### 🌍 Sales by Region")

        reg_data = (
            filtered.groupby("Region")["Sales"]
            .sum()
            .reset_index()
            .sort_values("Sales")
        )

        fig3 = px.bar(
            reg_data,
            x="Sales",
            y="Region",
            orientation="h",
            color="Sales",
            color_continuous_scale=[
                "#B8DFFF", "#318CE7", "#173B67"
            ]
        )

        fig3.update_layout(
            **common,
            height=370,
            coloraxis_showscale=False,
            xaxis_title="Sales ($)",
            yaxis_title=None
        )

        fig3.update_xaxes(gridcolor="#EAF1F9")
        fig3.update_yaxes(showgrid=False)

        st.plotly_chart(fig3, use_container_width=True)


    # ======================================
    # PROFIT ANALYSIS
    # ======================================

    st.markdown(
        '<div class="section-heading">💰 Profitability Analysis</div>',
        unsafe_allow_html=True
    )

    profit_data = (
        filtered.groupby("Category")
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum")
        )
        .reset_index()
    )

    profit_long = profit_data.melt(
        id_vars="Category",
        value_vars=["Sales", "Profit"],
        var_name="Metric",
        value_name="Amount"
    )

    fig4 = px.bar(
        profit_long,
        x="Category",
        y="Amount",
        color="Metric",
        barmode="group",
        color_discrete_map={
            "Sales": BLUE,
            "Profit": PURPLE
        }
    )

    fig4.update_layout(
        **common,
        height=390,
        xaxis_title=None,
        yaxis_title="Amount ($)",
        legend_title=None
    )

    fig4.update_xaxes(showgrid=False)
    fig4.update_yaxes(gridcolor="#EAF1F9")

    st.plotly_chart(fig4, use_container_width=True)


    # ======================================
    # TOP 10 PRODUCTS
    # ======================================

    if "Product Name" in filtered.columns:

        st.markdown(
            '<div class="section-heading">🏆 Top 10 Best-Selling Products</div>',
            unsafe_allow_html=True
        )

        products = (
            filtered.groupby("Product Name")["Sales"]
            .sum()
            .reset_index()
            .nlargest(10, "Sales")
            .sort_values("Sales")
        )

        fig5 = px.bar(
            products,
            x="Sales",
            y="Product Name",
            orientation="h",
            color="Sales",
            color_continuous_scale=[
                "#C7E8FF", "#62B0F0", "#246DB3"
            ]
        )

        fig5.update_layout(
            **common,
            height=500,
            coloraxis_showscale=False,
            xaxis_title="Sales ($)",
            yaxis_title=None
        )

        fig5.update_xaxes(gridcolor="#EAF1F9")
        fig5.update_yaxes(showgrid=False)

        st.plotly_chart(fig5, use_container_width=True)


    # ======================================
    # AUTOMATIC BUSINESS INSIGHTS
    # ======================================

    st.markdown(
        '<div class="section-heading">✨ Business Insights</div>',
        unsafe_allow_html=True
    )

    best_category = (
        filtered.groupby("Category")["Sales"]
        .sum().idxmax()
    )

    best_region = (
        filtered.groupby("Region")["Sales"]
        .sum().idxmax()
    )

    best_month = (
        filtered.groupby("Month")["Sales"]
        .sum().idxmax()
    )

    month_name = pd.Timestamp(
        year=2020,
        month=int(best_month),
        day=1
    ).strftime("%B")

    profit_margin = (
        total_profit / total_sales * 100
        if total_sales != 0 else 0
    )

    st.markdown(f"""
    <div class="insight-box">
        <h4>💎 ✧ Key Business Findings ✧</h4>
        <p>
            <b>Best Performing Category:</b> {best_category}<br>
            <b>Leading Region:</b> {best_region}<br>
            <b>Highest Sales Month:</b> {month_name}<br>
            <b>Profit Margin:</b> {profit_margin:.2f}%
        </p>
    </div>
    """, unsafe_allow_html=True)


    # ======================================
    # FOOTER
    # ======================================

    st.markdown("""
    <br>
    <div style="
        text-align:center;
        color:#8BA1BA;
        font-size:12px;
        padding:18px;
    ">
        ✧ ✦ SALESINSIGHT ✦ ✧
        <br>
        Ocean Blue Luxury Business Intelligence
        <br>
        <span style="color:#B5CBE2">
        Turning Data Into Beautiful Insights
        </span>
    </div>
    """, unsafe_allow_html=True)


except FileNotFoundError:

    st.error(
        "Sample - Superstore.csv tidak ditemukan. "
        "Pastikan file CSV berada di folder proyek."
    )

except Exception as e:

    st.error(f"Terjadi kesalahan: {e}")



