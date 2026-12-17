#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:33
# Distributed under terms of the MIT license.

"""

"""


import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# SALESINSIGHT | OCEAN BLUE LUXURY DASHBOARD
# ==========================================

st.markdown("""
<style>

/* ===== GLOBAL ===== */

.stApp {
    background:
        radial-gradient(circle at 90% 5%,
        rgba(107, 177, 255, 0.17), transparent 27%),
        linear-gradient(135deg, #F5FAFF 0%, #EDF5FF 50%, #F9FBFF 100%);
    color: #17345C;
}

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* ===== SIDEBAR ===== */

section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #102B50 0%,
        #174C82 65%,
        #12345C 100%
    );
}

section[data-testid="stSidebar"] * {
    color: #F4F9FF;
}

/* ===== HERO HEADER ===== */

.hero {
    position: relative;
    overflow: hidden;
    padding: 38px 40px;
    border-radius: 25px;
    margin-bottom: 30px;
    background:
        radial-gradient(circle at 85% 20%,
        rgba(255,255,255,0.42), transparent 23%),
        linear-gradient(115deg,
        #12345F 0%,
        #1764AE 52%,
        #72B9F2 100%);
    border: 1px solid rgba(255,255,255,0.65);
    box-shadow:
        0 15px 35px rgba(37, 105, 175, 0.19),
        inset 0 1px 2px rgba(255,255,255,0.55);
}

.hero::after {
    content: "✧";
    position: absolute;
    right: 8%;
    top: 8%;
    font-size: 115px;
    color: rgba(255,255,255,0.30);
    text-shadow: 0 0 25px white;
}

.hero-label {
    color: #D7ECFF;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 43px !important;
    font-weight: 850 !important;
    margin: 12px 0 8px 0 !important;
    text-shadow: 0 3px 15px rgba(0,0,0,0.13);
}

.hero p {
    color: #EAF5FF !important;
    font-size: 15px;
    margin-bottom: 0;
}

.hero-tag {
    display: inline-block;
    margin-top: 18px;
    padding: 8px 16px;
    border-radius: 30px;
    background: linear-gradient(135deg, #FFF9E8, #E8D19B);
    color: #24466C;
    font-weight: 750;
    font-size: 12px;
    box-shadow: 0 4px 14px rgba(255,255,255,0.2);
}

/* ===== SECTION HEADINGS ===== */

.section-heading {
    color: #173B67;
    font-size: 23px;
    font-weight: 800;
    margin: 32px 0 17px 0;
}

.section-subtitle {
    color: #8197B1;
    font-size: 13px;
    margin-top: -12px;
    margin-bottom: 20px;
}

/* ===== KPI CARDS ===== */

.kpi-card {
    position: relative;
    overflow: hidden;
    background: rgba(255,255,255,0.88);
    border: 1px solid rgba(255,255,255,0.95);
    border-radius: 20px;
    padding: 22px 19px;
    min-height: 155px;
    box-shadow:
        0 8px 24px rgba(41, 91, 145, 0.09),
        inset 0 1px 2px white;
    transition: all .25s ease;
}

.kpi-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 14px 30px rgba(41,91,145,0.16);
}

.kpi-card::after {
    content: "";
    position: absolute;
    width: 110px;
    height: 110px;
    border-radius: 50%;
    right: -40px;
    top: -45px;
    background: var(--glow);
    opacity: 0.17;
}

.kpi-card.sales {
    border-bottom: 4px solid #3289E8;
    --glow: #3289E8;
}

.kpi-card.profit {
    border-bottom: 4px solid #9972E8;
    --glow: #9972E8;
}

.kpi-card.orders {
    border-bottom: 4px solid #25B8B4;
    --glow: #25B8B4;
}

.kpi-card.quantity {
    border-bottom: 4px solid #F0AD63;
    --glow: #F0AD63;
}

.kpi-icon {
    font-size: 25px;
    margin-bottom: 10px;
}

.kpi-label {
    color: #8294AB;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1px;
}

.kpi-value {
    color: #183B66;
    font-size: clamp(19px, 2vw, 27px);
    font-weight: 850;
    margin-top: 8px;
    word-break: break-word;
}

.kpi-note {
    color: #91A2B7;
    font-size: 11px;
    margin-top: 6px;
}

/* ===== CHART PANELS ===== */

div[data-testid="stPlotlyChart"] {
    background: rgba(255,255,255,0.91);
    border: 1px solid rgba(255,255,255,0.95);
    border-radius: 20px;
    padding: 10px;
    box-shadow: 0 8px 24px rgba(41,91,145,0.07);
}

/* ===== METRICS ===== */

div[data-testid="stMetric"] {
    background: rgba(255,255,255,0.90);
    border: 1px solid #E3EDF9;
    border-radius: 17px;
    padding: 17px;
    box-shadow: 0 5px 18px rgba(41,91,145,0.06);
}

div[data-testid="stMetricValue"] {
    color: #287AC5;
    font-weight: 800;
}

/* ===== INFO PANEL ===== */

.info-panel {
    background: linear-gradient(
        115deg,
        rgba(255,255,255,0.96),
        rgba(231,244,255,0.96)
    );
    border: 1px solid white;
    border-radius: 20px;
    padding: 24px;
    box-shadow: 0 8px 24px rgba(41,91,145,0.08);
}

.info-title {
    color: #17416F;
    font-size: 17px;
    font-weight: 800;
    margin-bottom: 12px;
}

.info-description {
    color: #7189A5;
    font-size: 13px;
    line-height: 1.8;
}

/* ===== GENERAL ===== */

div[data-testid="stAlert"] {
    border-radius: 14px;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# LOAD DATASET
# ==========================================

@st.cache_data
def load_data():
    return pd.read_csv(
        "Sample - Superstore.csv",
        encoding="latin1"
    )


try:
    df = load_data()

    required_columns = [
        "Sales", "Profit", "Quantity", "Order ID"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        st.error(f"Kolom tidak ditemukan: {missing_columns}")
        st.stop()

    # Clean numerical columns
    for col in ["Sales", "Profit", "Quantity"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # KPI calculations
    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = df["Order ID"].nunique()
    total_quantity = df["Quantity"].sum()


    # ==========================================
    # HERO
    # ==========================================

    st.markdown("""
    <div class="hero">
        <div class="hero-label">
            ✦ BUSINESS INTELLIGENCE PLATFORM
        </div>
        <h1>SalesInsight</h1>
        <p>
            Superstore Sales Analytics Dashboard
            <br>
            Explore performance, discover trends,
            and transform data into business insights.
        </p>
        <div class="hero-tag">
            ✧ DATA-DRIVEN BUSINESS INTELLIGENCE
        </div>
    </div>
    """, unsafe_allow_html=True)


    # ==========================================
    # KPI CARDS
    # ==========================================

    st.markdown(
        '<div class="section-heading">✦ Business Performance</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">'
        'An overview of your Superstore business performance.'
        '</div>',
        unsafe_allow_html=True
    )

    cards = [
        {
            "class": "sales",
            "icon": "💎",
            "label": "TOTAL SALES",
            "value": f"${total_sales:,.2f}",
            "note": "Overall sales revenue"
        },
        {
            "class": "profit",
            "icon": "✨",
            "label": "TOTAL PROFIT",
            "value": f"${total_profit:,.2f}",
            "note": "Overall business profit"
        },
        {
            "class": "orders",
            "icon": "🛍️",
            "label": "TOTAL ORDERS",
            "value": f"{total_orders:,}",
            "note": "Unique transactions"
        },
        {
            "class": "quantity",
            "icon": "📦",
            "label": "TOTAL QUANTITY",
            "value": f"{total_quantity:,.0f}",
            "note": "Total units sold"
        }
    ]

    cols = st.columns(4)

    for col, card in zip(cols, cards):
        with col:
            st.markdown(f"""
            <div class="kpi-card {card['class']}">
                <div class="kpi-icon">{card['icon']}</div>
                <div class="kpi-label">{card['label']}</div>
                <div class="kpi-value">{card['value']}</div>
                <div class="kpi-note">{card['note']}</div>
            </div>
            """, unsafe_allow_html=True)


    # ==========================================
    # CHART SECTION
    # ==========================================

    st.markdown(
        '<div class="section-heading">✦ Sales Analytics</div>',
        unsafe_allow_html=True
    )

    chart1, chart2 = st.columns([1.65, 1])

    # ------------------------------------------
    # MONTHLY SALES TREND
    # ------------------------------------------

    with chart1:

        st.markdown("#### 📈 Sales Trend Over Time")

        if "Order Date" in df.columns:

            chart_df = df.copy()

            chart_df["Order Date"] = pd.to_datetime(
                chart_df["Order Date"],
                errors="coerce"
            )

            chart_df = chart_df.dropna(
                subset=["Order Date", "Sales"]
            )

            if not chart_df.empty:

                chart_df["Month"] = (
                    chart_df["Order Date"]
                    .dt.to_period("M")
                )

                monthly = (
                    chart_df.groupby("Month")["Sales"]
                    .sum()
                    .reset_index()
                )

                monthly["Month"] = (
                    monthly["Month"].dt.to_timestamp()
                )

                fig = px.area(
                    monthly,
                    x="Month",
                    y="Sales",
                    color_discrete_sequence=["#318CE7"]
                )

                fig.update_traces(
                    line=dict(width=3, color="#2479D1"),
                    fillcolor="rgba(49,140,231,0.16)",
                    hovertemplate=
                    "<b>%{x|%B %Y}</b><br>"
                    "Sales: $%{y:,.2f}<extra></extra>"
                )

                fig.update_layout(
                    height=350,
                    margin=dict(l=15, r=15, t=20, b=15),
                    paper_bgcolor="rgba(255,255,255,0)",
                    plot_bgcolor="rgba(255,255,255,0)",
                    font=dict(
                        family="Arial",
                        color="#59718E"
                    ),
                    xaxis_title=None,
                    yaxis_title="Sales ($)",
                    showlegend=False,
                    hoverlabel=dict(
                        bgcolor="#173B67",
                        font_color="white"
                    )
                )

                fig.update_xaxes(
                    showgrid=False,
                    linecolor="#DCE9F6"
                )

                fig.update_yaxes(
                    gridcolor="#EAF1F9",
                    zeroline=False
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            else:
                st.info("Data tanggal tidak dapat dibaca.")

        else:
            st.info("Kolom Order Date tidak ditemukan.")


    # ------------------------------------------
    # SALES BY CATEGORY
    # ------------------------------------------

    with chart2:

        st.markdown("#### 🍩 Sales by Category")

        if "Category" in df.columns:

            category = (
                df.groupby("Category")["Sales"]
                .sum()
                .reset_index()
                .sort_values("Sales", ascending=False)
            )

            fig2 = px.pie(
                category,
                names="Category",
                values="Sales",
                hole=0.64,
                color_discrete_sequence=[
                    "#3289E8",
                    "#9B7BE8",
                    "#36BDB5",
                    "#F0AD63"
                ]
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
                hovertemplate=
                "<b>%{label}</b><br>"
                "Sales: $%{value:,.2f}<br>"
                "Share: %{percent}<extra></extra>"
            )

            fig2.update_layout(
                height=350,
                margin=dict(l=10, r=10, t=20, b=15),
                paper_bgcolor="rgba(255,255,255,0)",
                plot_bgcolor="rgba(255,255,255,0)",
                font=dict(color="#59718E"),
                legend=dict(
                    orientation="h",
                    yanchor="bottom",
                    y=-0.12,
                    xanchor="center",
                    x=0.5
                ),
                showlegend=True
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

        else:
            st.info("Kolom Category tidak ditemukan.")


    # ==========================================
    # DATASET INFORMATION
    # ==========================================

    st.markdown(
        '<div class="section-heading">✦ Dataset Overview</div>',
        unsafe_allow_html=True
    )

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
            unique_products = df["Product Name"].nunique()
        else:
            unique_products = 0

        st.metric(
            "📦 Unique Products",
            f"{unique_products:,}"
        )


    # ==========================================
    # ABOUT SALESINSIGHT
    # ==========================================

    st.markdown("""
    <div class="info-panel">
        <div class="info-title">
            ✨ About SalesInsight
        </div>
        <div class="info-description">
            SalesInsight is a Business Intelligence application
            developed to analyze Superstore sales performance.
            Through interactive data visualization and key
            performance indicators, this platform helps users
            explore sales trends, product categories, and
            business performance to support data-driven decisions.
        </div>
    </div>
    """, unsafe_allow_html=True)


except FileNotFoundError:

    st.error(
        "Dataset Sample - Superstore.csv tidak ditemukan. "
        "Pastikan file CSV berada di folder proyek yang sama."
    )

except Exception as e:

    st.error(f"Terjadi kesalahan: {e}")

