#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:33
# Distributed under terms of the MIT license.

"""

"""


import os
import streamlit as st
import pandas as pd
import plotly.express as px

# ==================================================
# SALESINSIGHT - PREMIUM OCEAN BLUE DASHBOARD
# ==================================================

# ================= CUSTOM CSS ====================

st.markdown("""
<style>

/* GLOBAL BACKGROUND */
.stApp {
    background:
        radial-gradient(ellipse at 80% 0%,
        rgba(115,180,255,0.17), transparent 35%),
        linear-gradient(135deg, #F4F8FF, #EAF3FF 55%, #F8FBFF);
    color: #19365D;
}

.block-container {
    max-width: 1500px;
    padding: 1.5rem 2rem 3rem 2rem;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: linear-gradient(
        165deg,
        #09254B 0%,
        #123D70 55%,
        #0B2B53 100%
    );
    border-right: 1px solid rgba(255,255,255,0.12);
}

section[data-testid="stSidebar"] * {
    color: #F2F8FF;
}

section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #D8E9FF;
}

/* HERO BANNER */
.hero {
    position: relative;
    overflow: hidden;
    min-height: 220px;
    padding: 34px 38px;
    border-radius: 23px;
    margin-bottom: 27px;

    background:
        radial-gradient(circle at 82% 18%,
        rgba(255,255,255,0.45), transparent 17%),
        radial-gradient(circle at 72% 110%,
        rgba(87,190,255,0.5), transparent 35%),
        linear-gradient(
            112deg,
            #0B2D5B 0%,
            #1766AE 50%,
            #83C6FA 100%
        );

    border: 1px solid rgba(255,255,255,0.85);

    box-shadow:
        0 13px 35px rgba(37,105,175,0.20),
        inset 0 1px 3px rgba(255,255,255,0.55);
}

.hero::before {
    content: "✦";
    position: absolute;
    top: 16px;
    right: 36%;
    color: white;
    font-size: 23px;
    text-shadow: 0 0 12px white, 0 0 25px #BFE7FF;
}

.hero::after {
    content: "✧";
    position: absolute;
    right: 8%;
    top: 20%;
    font-size: 105px;
    color: rgba(255,255,255,0.30);
    text-shadow: 0 0 30px white;
}

.hero-label {
    color: #CDEAFF;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 43px !important;
    font-weight: 850 !important;
    letter-spacing: -1.5px;
    margin: 12px 0 3px 0 !important;
    text-shadow: 0 3px 15px rgba(0,0,0,0.15);
}

.hero h1 span {
    color: #FFE6A6;
}

.hero p {
    color: #E5F4FF !important;
    font-size: 14px;
    margin: 5px 0 0 0;
    line-height: 1.7;
}

.hero-tag {
    display: inline-block;
    margin-top: 17px;
    padding: 8px 17px;
    border-radius: 30px;
    background: linear-gradient(135deg, #FFF8E8, #F0D18C);
    color: #24466C;
    font-size: 11px;
    font-weight: 800;
    box-shadow: 0 4px 15px rgba(255,230,166,0.35);
}

/* SECTION HEADINGS */
.section-heading {
    color: #173C69;
    font-size: 21px;
    font-weight: 850;
    margin: 29px 0 4px 0;
}

.section-subtitle {
    color: #8298B2;
    font-size: 12px;
    margin-bottom: 17px;
}

/* KPI CARDS */
.kpi-card {
    position: relative;
    overflow: hidden;
    min-height: 137px;
    padding: 19px 17px;
    border-radius: 18px;
    background: rgba(255,255,255,0.88);
    border: 1px solid rgba(255,255,255,0.95);

    box-shadow:
        0 7px 20px rgba(42,91,145,0.09),
        inset 0 1px 2px white;

    transition: all 0.25s ease;
}

.kpi-card:hover {
    transform: translateY(-5px);
    box-shadow:
        0 14px 27px rgba(42,91,145,0.16),
        0 0 15px rgba(120,190,255,0.12);
}

.kpi-card::after {
    content: "";
    position: absolute;
    width: 105px;
    height: 105px;
    right: -39px;
    top: -43px;
    border-radius: 50%;
    background: var(--accent);
    opacity: 0.13;
}

.kpi-sales {
    border-bottom: 4px solid #3C91EA;
    --accent: #3C91EA;
}

.kpi-profit {
    border-bottom: 4px solid #A17AE8;
    --accent: #A17AE8;
}

.kpi-orders {
    border-bottom: 4px solid #37BDB5;
    --accent: #37BDB5;
}

.kpi-quantity {
    border-bottom: 4px solid #E8A951;
    --accent: #E8A951;
}

.kpi-icon {
    font-size: 23px;
    margin-bottom: 7px;
}

.kpi-label {
    color: #8295AD;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
}

.kpi-value {
    color: #193B68;
    font-size: clamp(18px, 1.8vw, 24px);
    font-weight: 850;
    margin-top: 6px;
    word-break: break-word;
}

.kpi-note {
    color: #91A3B9;
    font-size: 10px;
    margin-top: 5px;
}

/* CHART PANELS */
.chart-panel {
    background: rgba(255,255,255,0.88);
    border: 1px solid rgba(255,255,255,0.95);
    border-radius: 19px;
    padding: 17px;
    box-shadow: 0 7px 23px rgba(42,91,145,0.075);
    margin-bottom: 10px;
}

.chart-title {
    color: #193C68;
    font-size: 15px;
    font-weight: 800;
    margin-bottom: 2px;
}

.chart-subtitle {
    color: #94A5BA;
    font-size: 11px;
    margin-bottom: 8px;
}

/* DATASET METRICS */
div[data-testid="stMetric"] {
    background: rgba(255,255,255,0.91);
    border: 1px solid white;
    border-radius: 16px;
    padding: 17px;
    box-shadow: 0 6px 19px rgba(42,91,145,0.07);
}

div[data-testid="stMetricLabel"] {
    color: #8296AF;
}

div[data-testid="stMetricValue"] {
    color: #287FCB;
    font-weight: 850;
}

/* ABOUT PANEL */
.info-panel {
    position: relative;
    overflow: hidden;
    padding: 23px;
    border-radius: 19px;
    background: linear-gradient(
        115deg,
        #FFFFFF 0%,
        #EDF6FF 100%
    );
    border: 1px solid white;
    box-shadow: 0 7px 23px rgba(42,91,145,0.08);
}

.info-title {
    color: #194574;
    font-size: 16px;
    font-weight: 850;
    margin-bottom: 9px;
}

.info-description {
    color: #7189A5;
    font-size: 12px;
    line-height: 1.8;
}

/* PLOTLY */
div[data-testid="stPlotlyChart"] {
    border-radius: 14px;
}

/* DIVIDER */
hr {
    border-color: #DFEAF7;
}

/* BUTTONS */
.stButton > button {
    border-radius: 12px;
    border: 1px solid #B7D8F7;
    background: linear-gradient(120deg, #FFFFFF, #EAF5FF);
    color: #246EAE;
    font-weight: 700;
}

.stButton > button:hover {
    border-color: #388FE0;
    color: #145C9C;
}

/* RESPONSIVE */
@media (max-width: 768px) {
    .block-container {
        padding: 1rem;
    }

    .hero {
        padding: 25px;
    }

    .hero h1 {
        font-size: 32px !important;
    }
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# LOAD DATASET
# ==================================================

@st.cache_data
def load_data():

    possible_paths = [
        "Sample - Superstore.csv",
        os.path.join("data", "Sample - Superstore.csv")
    ]

    for path in possible_paths:
        if os.path.exists(path):
            return pd.read_csv(path, encoding="latin1")

    raise FileNotFoundError(
        "Sample - Superstore.csv tidak ditemukan."
    )


try:

    df = load_data()

    # Validate columns
    required_columns = [
        "Sales",
        "Profit",
        "Quantity",
        "Order ID"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        st.error(f"Kolom tidak ditemukan: {missing_columns}")
        st.stop()

    # Clean numeric data
    for col in ["Sales", "Profit", "Quantity"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["Sales", "Profit", "Quantity"])

    # KPI
    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = df["Order ID"].nunique()
    total_quantity = df["Quantity"].sum()


    # ==================================================
    # HERO BANNER
    # ==================================================

    st.markdown("""
    <div class="hero">
        <div class="hero-label">
            ✦ BUSINESS INTELLIGENCE PLATFORM
        </div>

        <h1>Sales<span>Insight</span></h1>

        <p>
            <b>Superstore Sales Analytics Dashboard</b><br>
            Explore sales performance, discover valuable insights,
            and transform business data into better decisions.
        </p>

        <div class="hero-tag">
            ✧ EXPLORE DASHBOARD &nbsp; →
        </div>
    </div>
    """, unsafe_allow_html=True)


    # ==================================================
    # KPI SECTION
    # ==================================================

    st.markdown("""
    <div class="section-heading">
        ✦ Business Performance
    </div>
    <div class="section-subtitle">
        A quick overview of your business performance.
    </div>
    """, unsafe_allow_html=True)

    kpis = [
        {
            "class": "kpi-sales",
            "icon": "🛒",
            "label": "TOTAL SALES",
            "value": f"${total_sales:,.2f}",
            "note": "Overall sales revenue"
        },
        {
            "class": "kpi-profit",
            "icon": "📈",
            "label": "TOTAL PROFIT",
            "value": f"${total_profit:,.2f}",
            "note": "Overall business profit"
        },
        {
            "class": "kpi-orders",
            "icon": "◈",
            "label": "TOTAL ORDERS",
            "value": f"{total_orders:,}",
            "note": "Unique transactions"
        },
        {
            "class": "kpi-quantity",
            "icon": "📦",
            "label": "TOTAL QUANTITY",
            "value": f"{total_quantity:,.0f}",
            "note": "Total units sold"
        }
    ]

    cols = st.columns(4)

    for col, item in zip(cols, kpis):

        with col:

            st.markdown(f"""
            <div class="kpi-card {item['class']}">

                <div class="kpi-icon">
                    {item['icon']}
                </div>

                <div class="kpi-label">
                    {item['label']}
                </div>

                <div class="kpi-value">
                    {item['value']}
                </div>

                <div class="kpi-note">
                    {item['note']}
                </div>

            </div>
            """, unsafe_allow_html=True)


    # ==================================================
    # SALES ANALYTICS
    # ==================================================

    st.markdown("""
    <div class="section-heading">
        ✦ Sales Analytics
    </div>
    <div class="section-subtitle">
        Understand your sales trends and category contribution.
    </div>
    """, unsafe_allow_html=True)

    chart_left, chart_right = st.columns([1.65, 1])


    # ==================================================
    # MONTHLY SALES TREND
    # ==================================================

    with chart_left:

        st.markdown("""
        <div class="chart-panel">
            <div class="chart-title">
                📊 Sales Trend Over Time
            </div>
            <div class="chart-subtitle">
                Monthly revenue performance
            </div>
        </div>
        """, unsafe_allow_html=True)

        if "Order Date" in df.columns:

            date_df = df.copy()

            date_df["Order Date"] = pd.to_datetime(
                date_df["Order Date"],
                errors="coerce"
            )

            date_df = date_df.dropna(
                subset=["Order Date"]
            )

            if not date_df.empty:

                date_df["Month"] = (
                    date_df["Order Date"]
                    .dt.to_period("M")
                    .dt.to_timestamp()
                )

                monthly_sales = (
                    date_df.groupby("Month", as_index=False)["Sales"]
                    .sum()
                    .sort_values("Month")
                )

                fig = px.area(
                    monthly_sales,
                    x="Month",
                    y="Sales"
                )

                fig.update_traces(
                    line=dict(
                        color="#287ED0",
                        width=3
                    ),
                    fillcolor="rgba(64,151,231,0.19)",
                    mode="lines+markers",
                    marker=dict(
                        size=6,
                        color="#FFFFFF",
                        line=dict(
                            color="#287ED0",
                            width=2
                        )
                    ),
                    hovertemplate=(
                        "<b>%{x|%b %Y}</b><br>"
                        "Sales: $%{y:,.2f}"
                        "<extra></extra>"
                    )
                )

                fig.update_layout(
                    height=315,
                    margin=dict(l=10, r=15, t=15, b=10),
                    paper_bgcolor="rgba(255,255,255,0)",
                    plot_bgcolor="rgba(255,255,255,0)",
                    font=dict(
                        family="Arial",
                        color="#6D86A3",
                        size=10
                    ),
                    showlegend=False,
                    xaxis_title=None,
                    yaxis_title="Sales ($)",
                    hoverlabel=dict(
                        bgcolor="#173D69",
                        font_color="white"
                    )
                )

                fig.update_xaxes(
                    showgrid=False,
                    linecolor="#DDEAF7",
                    tickformat="%b"
                )

                fig.update_yaxes(
                    showgrid=True,
                    gridcolor="#E9F1FA",
                    zeroline=False,
                    tickprefix="$",
                    tickformat="~s"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            else:
                st.info("Data tanggal tidak tersedia.")

        else:
            st.info("Kolom Order Date tidak ditemukan.")


    # ==================================================
    # CATEGORY DONUT CHART
    # ==================================================

    with chart_right:

        st.markdown("""
        <div class="chart-panel">
            <div class="chart-title">
                ◉ Sales by Category
            </div>
            <div class="chart-subtitle">
                Revenue contribution by product category
            </div>
        </div>
        """, unsafe_allow_html=True)

        if "Category" in df.columns:

            category_sales = (
                df.groupby("Category", as_index=False)["Sales"]
                .sum()
                .sort_values("Sales", ascending=False)
            )

            fig2 = px.pie(
                category_sales,
                names="Category",
                values="Sales",
                hole=0.66,
                color="Category",
                color_discrete_map={
                    "Technology": "#368EE0",
                    "Furniture": "#9B85E9",
                    "Office Supplies": "#F1B75E"
                }
            )

            fig2.update_traces(
                textposition="inside",
                textinfo="percent",
                marker=dict(
                    line=dict(
                        color="white",
                        width=4
                    )
                ),
                hovertemplate=(
                    "<b>%{label}</b><br>"
                    "Sales: $%{value:,.2f}<br>"
                    "Contribution: %{percent}"
                    "<extra></extra>"
                )
            )

            fig2.update_layout(
                height=315,
                margin=dict(l=5, r=5, t=10, b=20),
                paper_bgcolor="rgba(255,255,255,0)",
                plot_bgcolor="rgba(255,255,255,0)",
                font=dict(
                    family="Arial",
                    color="#6D86A3",
                    size=10
                ),
                legend=dict(
                    orientation="h",
                    yanchor="bottom",
                    y=-0.13,
                    xanchor="center",
                    x=0.5,
                    font=dict(size=10)
                )
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

        else:
            st.info("Kolom Category tidak ditemukan.")


    # ==================================================
    # DATASET INFORMATION
    # ==================================================

    st.markdown("""
    <div class="section-heading">
        ✦ Dataset Information
    </div>
    <div class="section-subtitle">
        An overview of the dataset used in SalesInsight.
    </div>
    """, unsafe_allow_html=True)

    info1, info2, info3 = st.columns(3)

    with info1:
        st.metric(
            "📄 Total Records",
            f"{df.shape[0]:,}"
        )

    with info2:
        st.metric(
            "▦ Total Columns",
            f"{df.shape[1]:,}"
        )

    with info3:

        if "Product Name" in df.columns:
            product_count = df["Product Name"].nunique()
        else:
            product_count = 0

        st.metric(
            "📦 Unique Products",
            f"{product_count:,}"
        )


    # ==================================================
    # ABOUT SALESINSIGHT
    # ==================================================

    st.markdown("""
    <div class="info-panel">

        <div class="info-title">
            ✨ About SalesInsight
        </div>

        <div class="info-description">
            SalesInsight is a Business Intelligence application
            developed to explore and analyze Superstore sales data.
            It provides key performance indicators, interactive
            visualizations, and sales performance insights to
            support data-driven business decisions.
        </div>

    </div>
    """, unsafe_allow_html=True)


except FileNotFoundError as e:

    st.error(str(e))

except Exception as e:

    st.error(f"Terjadi kesalahan: {e}")
