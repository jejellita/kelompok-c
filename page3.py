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
import plotly.graph_objects as go

# =========================================================
# SALESINSIGHT - PAGE 3
# BUSINESS ANALYTICS & INSIGHTS
# Ocean Blue | Pearl White | Glassmorphism | Subtle Shine
# =========================================================


# ---------------------------------------------------------
# 1. PREMIUM DESIGN
# ---------------------------------------------------------

st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at 90% 5%,
        rgba(151,218,250,0.20), transparent 27%),
        linear-gradient(135deg,
        #F7FBFF 0%, #EDF6FD 55%, #FFFFFF 100%);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: #163B60 !important;
    letter-spacing: -0.5px;
}

p {
    color: #536F89;
}

/* Premium KPI Cards */
[data-testid="stMetric"] {
    position: relative;
    overflow: hidden;
    background: linear-gradient(
        135deg,
        #FFFFFF 0%,
        #EDF7FF 55%,
        #FFFFFF 100%
    );
    border: 1px solid #D8EAF7;
    border-top: 2px solid #9BD5F0;
    border-radius: 19px;
    padding: 20px;
    box-shadow:
        0 8px 25px rgba(39,104,151,0.09),
        inset 0 1px 5px rgba(255,255,255,0.95);
    transition: 0.3s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    box-shadow:
        0 12px 28px rgba(39,104,151,0.16),
        0 0 14px rgba(104,197,240,0.25);
}

[data-testid="stMetricLabel"] {
    color: #63819C;
}

[data-testid="stMetricValue"] {
    color: #174D78;
    font-weight: 700;
}

/* Elegant Section Divider */
.section-divider {
    height: 2px;
    background: linear-gradient(
        90deg,
        transparent,
        #83C9E9,
        #D7B66F,
        #83C9E9,
        transparent
    );
    margin: 25px 0;
    border-radius: 10px;
}

/* Glass Insight Cards */
.insight-card {
    background: linear-gradient(
        125deg,
        rgba(255,255,255,0.98),
        rgba(229,244,255,0.94),
        rgba(255,255,255,0.98)
    );
    border: 1px solid #D6EAF7;
    border-left: 4px solid #63B8DF;
    border-radius: 17px;
    padding: 20px;
    margin-bottom: 13px;
    box-shadow:
        0 7px 22px rgba(43,112,157,0.08),
        inset 0 1px 5px white;
    transition: 0.3s ease;
}

.insight-card:hover {
    transform: translateY(-3px);
    box-shadow:
        0 12px 25px rgba(43,112,157,0.14),
        0 0 12px rgba(126,206,240,0.20);
}

.gold-text {
    color: #B38B43;
    font-weight: 700;
}

.hero-card {
    background: linear-gradient(
        115deg,
        #12345B,
        #17628F,
        #399DC5
    );
    border: 1px solid rgba(255,255,255,0.5);
    border-radius: 23px;
    padding: 28px;
    color: white;
    box-shadow:
        0 12px 30px rgba(23,83,130,0.18),
        inset 0 1px 10px rgba(255,255,255,0.20);
    position: relative;
    overflow: hidden;
}

.hero-card h2 {
    color: white !important;
}

.hero-card p {
    color: #E4F4FF !important;
}

.small-caption {
    color: #7893AA;
    font-size: 13px;
}

.stButton button {
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# 2. HEADER
# ---------------------------------------------------------

st.markdown("""
<div class="hero-card">
    <div style="font-size:13px; letter-spacing:3px;
                color:#BFEAFF; font-weight:600;">
        SALESINSIGHT / BUSINESS INTELLIGENCE
    </div>
    <h2 style="font-size:34px; margin-top:12px;">
        ✦ Business Analytics & Insights
    </h2>
    <p style="font-size:16px;">
        Discover business performance, understand profitability,
        and transform sales data into meaningful decisions.
    </p>
    <div style="color:#F2D99F; font-size:13px;">
        ✧ DATA-DRIVEN DECISION MAKING ✧
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-divider"></div>',
            unsafe_allow_html=True)


# ---------------------------------------------------------
# 3. LOAD DATASET
# ---------------------------------------------------------

@st.cache_data
def load_data():

    file_name = "Sample - Superstore.csv"

    try:
        data = pd.read_csv(
            file_name,
            encoding="latin1"
        )
    except FileNotFoundError:
        raise FileNotFoundError(
            f"File {file_name} tidak ditemukan."
        )

    data.columns = data.columns.str.strip()

    required_columns = [
        "Sales",
        "Profit",
        "Discount",
        "Category",
        "Sub-Category",
        "Segment",
        "Region",
        "Order Date",
        "Product Name"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Kolom dataset tidak lengkap: {missing_columns}"
        )

    # Convert numeric columns
    numeric_columns = [
        "Sales", "Profit", "Discount",
        "Quantity"
    ]

    for col in numeric_columns:
        if col in data.columns:
            data[col] = pd.to_numeric(
                data[col], errors="coerce"
            )

    # Convert date
    data["Order Date"] = pd.to_datetime(
        data["Order Date"], errors="coerce"
    )

    # Remove incomplete analysis records
    data = data.dropna(
        subset=[
            "Sales", "Profit", "Discount",
            "Category", "Sub-Category",
            "Segment", "Region", "Order Date"
        ]
    )

    if data.empty:
        raise ValueError(
            "Dataset tidak memiliki baris valid untuk dianalisis."
        )

    return data


try:
    df = load_data()

except Exception as error:
    st.error(f"Terjadi kesalahan saat membaca dataset: {error}")
    st.stop()


# ---------------------------------------------------------
# 4. INTERACTIVE FILTERS
# ---------------------------------------------------------

st.subheader("🎛️ Explore Your Data")

st.caption(
    "Gunakan filter berikut untuk menyesuaikan hasil analisis."
)

years = sorted(
    df["Order Date"].dt.year.unique().tolist()
)

categories = sorted(
    df["Category"].dropna().unique().tolist()
)

regions = sorted(
    df["Region"].dropna().unique().tolist()
)

f1, f2, f3 = st.columns(3)

with f1:
    selected_years = st.multiselect(
        "📅 Order Year",
        years,
        default=years,
        key="analytics_years"
    )

with f2:
    selected_categories = st.multiselect(
        "📦 Product Category",
        categories,
        default=categories,
        key="analytics_categories"
    )

with f3:
    selected_regions = st.multiselect(
        "🌎 Region",
        regions,
        default=regions,
        key="analytics_regions"
    )

filtered_df = df[
    df["Order Date"].dt.year.isin(selected_years)
    & df["Category"].isin(selected_categories)
    & df["Region"].isin(selected_regions)
].copy()

if filtered_df.empty:
    st.warning(
        "Tidak ada data yang sesuai dengan filter. "
        "Silakan pilih tahun, kategori, atau wilayah lain."
    )
    st.stop()


# ---------------------------------------------------------
# 5. PERFORMANCE OVERVIEW
# ---------------------------------------------------------

st.markdown('<div class="section-divider"></div>',
            unsafe_allow_html=True)

st.subheader("💎 Business Performance Overview")

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()

if "Order ID" in filtered_df.columns:
    total_orders = filtered_df["Order ID"].nunique()
else:
    total_orders = len(filtered_df)

if "Quantity" in filtered_df.columns:
    total_quantity = filtered_df["Quantity"].sum()
else:
    total_quantity = 0

profit_margin = (
    total_profit / total_sales * 100
    if total_sales != 0 else 0
)

k1, k2, k3, k4 = st.columns(4)

k1.metric("Total Sales", f"${total_sales:,.2f}")
k2.metric("Total Profit", f"${total_profit:,.2f}")
k3.metric("Total Orders", f"{total_orders:,}")
k4.metric("Profit Margin", f"{profit_margin:.2f}%")


# ---------------------------------------------------------
# 6. PROFIT & LOSS BY SUB-CATEGORY
# ---------------------------------------------------------

st.markdown('<div class="section-divider"></div>',
            unsafe_allow_html=True)

st.header("01 | Profit & Loss by Sub-Category")

st.caption(
    "Identify profitable products and subcategories "
    "that contribute to business losses."
)

subcat = (
    filtered_df.groupby("Sub-Category")
    .agg(
        Total_Profit=("Profit", "sum"),
        Total_Sales=("Sales", "sum")
    )
    .reset_index()
    .sort_values("Total_Profit", ascending=True)
)

subcat["Performance"] = subcat["Total_Profit"].apply(
    lambda x: "Profitable" if x >= 0 else "Loss"
)

fig_profit = px.bar(
    subcat,
    x="Total_Profit",
    y="Sub-Category",
    orientation="h",
    color="Performance",
    color_discrete_map={
        "Profitable": "#299CC8",
        "Loss": "#DE8585"
    },
    hover_data={
        "Total_Sales": ":,.2f",
        "Total_Profit": ":,.2f"
    },
    labels={
        "Total_Profit": "Total Profit ($)",
        "Sub-Category": "Sub-Category"
    }
)

fig_profit.add_vline(
    x=0,
    line_dash="dash",
    line_color="#D1A95E"
)

fig_profit.update_layout(
    template="plotly_white",
    height=530,
    plot_bgcolor="rgba(255,255,255,0)",
    paper_bgcolor="rgba(255,255,255,0)",
    margin=dict(l=10, r=20, t=25, b=20),
    legend_title="Performance"
)

st.plotly_chart(
    fig_profit,
    use_container_width=True
)

best_product = subcat.loc[
    subcat["Total_Profit"].idxmax()
]

worst_product = subcat.loc[
    subcat["Total_Profit"].idxmin()
]

p1, p2 = st.columns(2)

with p1:
    st.metric(
        "🏆 Highest Profit",
        best_product["Sub-Category"],
        f"${best_product['Total_Profit']:,.2f}"
    )

with p2:
    st.metric(
        "⚠️ Lowest Profit",
        worst_product["Sub-Category"],
        f"${worst_product['Total_Profit']:,.2f}"
    )

st.markdown(
    "**Business interpretation:** Subkategori dengan profit "
    "negatif perlu dievaluasi dari sisi biaya, harga jual, "
    "dan strategi promosi."
)


# ---------------------------------------------------------
# 7. DISCOUNT IMPACT ANALYSIS
# ---------------------------------------------------------

st.markdown('<div class="section-divider"></div>',
            unsafe_allow_html=True)

st.header("02 | Discount Impact Analysis")

st.caption(
    "Explore the relationship between discount levels "
    "and business profitability."
)

discount_df = filtered_df.copy()

discount_bins = [
    float("-inf"), 0, 0.10, 0.20,
    0.30, 0.50, float("inf")
]

discount_labels = [
    "0% or Below",
    "1–10%",
    "11–20%",
    "21–30%",
    "31–50%",
    "Above 50%"
]

discount_df["Discount Group"] = pd.cut(
    discount_df["Discount"],
    bins=discount_bins,
    labels=discount_labels,
    include_lowest=True
)

discount_analysis = (
    discount_df.groupby(
        "Discount Group",
        observed=True
    )
    .agg(
        Average_Profit=("Profit", "mean"),
        Total_Sales=("Sales", "sum"),
        Transactions=("Profit", "count")
    )
    .reset_index()
    .dropna(subset=["Average_Profit"])
)

d1, d2 = st.columns(2)

with d1:
    st.markdown("#### Average Profit by Discount")

    fig_discount = px.bar(
        discount_analysis,
        x="Discount Group",
        y="Average_Profit",
        color="Average_Profit",
        color_continuous_scale=[
            "#DF8585",
            "#B7DFF1",
            "#278EBE"
        ],
        labels={
            "Discount Group": "Discount Level",
            "Average_Profit": "Average Profit ($)"
        }
    )

    fig_discount.add_hline(
        y=0,
        line_dash="dash",
        line_color="#C69D52"
    )

    fig_discount.update_layout(
        template="plotly_white",
        height=410,
        coloraxis_showscale=False,
        xaxis_tickangle=-20
    )

    st.plotly_chart(
        fig_discount,
        use_container_width=True
    )

with d2:
    st.markdown("#### Sales by Discount Level")

    fig_discount_sales = px.bar(
        discount_analysis,
        x="Discount Group",
        y="Total_Sales",
        color="Total_Sales",
        color_continuous_scale=[
            "#C9E9F8",
            "#278EBE"
        ],
        labels={
            "Discount Group": "Discount Level",
            "Total_Sales": "Total Sales ($)"
        }
    )

    fig_discount_sales.update_layout(
        template="plotly_white",
        height=410,
        coloraxis_showscale=False,
        xaxis_tickangle=-20
    )

    st.plotly_chart(
        fig_discount_sales,
        use_container_width=True
    )


# Scatter relationship
st.markdown("#### Discount vs Profit Relationship")

scatter_data = filtered_df.copy()

if len(scatter_data) > 4000:
    scatter_data = scatter_data.sample(
        n=4000,
        random_state=42
    )

fig_scatter = px.scatter(
    scatter_data,
    x="Discount",
    y="Profit",
    color="Category",
    opacity=0.55,
    hover_data=["Sales", "Sub-Category"],
    color_discrete_sequence=[
        "#238DBD",
        "#65B8DB",
        "#C5A15B"
    ],
    labels={
        "Discount": "Discount Rate",
        "Profit": "Profit ($)"
    }
)

fig_scatter.add_hline(
    y=0,
    line_dash="dash",
    line_color="#D18D8D"
)

fig_scatter.update_layout(
    template="plotly_white",
    height=430
)

st.plotly_chart(
    fig_scatter,
    use_container_width=True
)

correlation = filtered_df[
    ["Discount", "Profit"]
].corr().iloc[0, 1]

if pd.notna(correlation):
    st.info(
        f"📊 Discount-Profit Correlation: {correlation:.3f}. "
        "Korelasi negatif menunjukkan hubungan linear negatif, "
        "sedangkan korelasi positif menunjukkan hubungan linear "
        "positif. Korelasi tidak membuktikan sebab-akibat."
    )
else:
    st.info(
        "Korelasi tidak dapat dihitung karena variasi data "
        "tidak mencukupi."
    )


# ---------------------------------------------------------
# 7B. PRODUCTS WITH THE HIGHEST AVERAGE DISCOUNT
# ---------------------------------------------------------

st.markdown('<div class="section-divider"></div>',
            unsafe_allow_html=True)

st.subheader("✦ Products with the Highest Average Discount")

st.caption(
    "Identify the products receiving the highest average "
    "discount based on the selected filters."
)

product_discount = (
    filtered_df.groupby("Product Name")
    .agg(
        Average_Discount=("Discount", "mean"),
        Total_Transactions=("Discount", "count"),
        Total_Sales=("Sales", "sum")
    )
    .reset_index()
    .sort_values("Average_Discount", ascending=False)
    .head(10)
)

if not product_discount.empty:

    fig_product_discount = px.bar(
        product_discount.sort_values(
            "Average_Discount", ascending=True
        ),
        x="Average_Discount",
        y="Product Name",
        orientation="h",
        color="Average_Discount",
        color_continuous_scale=[
            "#D7ECF8",
            "#65B8DB",
            "#17628F"
        ],
        hover_data={
            "Average_Discount": ":.2%",
            "Total_Transactions": True,
            "Total_Sales": ":,.2f"
        },
        labels={
            "Average_Discount": "Average Discount",
            "Product Name": "Product Name",
            "Total_Transactions": "Transactions",
            "Total_Sales": "Total Sales ($)"
        }
    )

    fig_product_discount.update_layout(
        template="plotly_white",
        height=520,
        coloraxis_showscale=False,
        plot_bgcolor="rgba(255,255,255,0)",
        paper_bgcolor="rgba(255,255,255,0)",
        margin=dict(l=10, r=20, t=25, b=20),
        xaxis_tickformat=".0%"
    )

    st.plotly_chart(
        fig_product_discount,
        use_container_width=True
    )

    highest_discount_product = product_discount.iloc[0]

    st.info(
        f"✦ Product with the highest average discount: "
        f"**{highest_discount_product['Product Name']}** "
        f"({highest_discount_product['Average_Discount']:.2%})."
    )

else:
    st.warning(
        "No product discount data is available "
        "for the selected filters."
    )

# ---------------------------------------------------------
# 8. CUSTOMER SEGMENT ANALYSIS
# ---------------------------------------------------------

st.markdown('<div class="section-divider"></div>',
            unsafe_allow_html=True)

st.header("03 | Customer Segment Analysis")

st.caption(
    "Understand how each customer segment contributes "
    "to sales and profitability."
)

segment = (
    filtered_df.groupby("Segment")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Average_Discount=("Discount", "mean"),
        Total_Orders=(
            "Order ID", "nunique"
        ) if "Order ID" in filtered_df.columns
        else ("Profit", "count")
    )
    .reset_index()
)

segment["Profit Margin"] = (
    segment["Total_Profit"]
    / segment["Total_Sales"].replace(0, float("nan"))
    * 100
)

s1, s2 = st.columns(2)

with s1:
    fig_segment_sales = px.pie(
        segment,
        names="Segment",
        values="Total_Sales",
        hole=0.58,
        title="Sales Contribution by Segment",
        color_discrete_sequence=[
            "#17628F",
            "#4BA9D1",
            "#B6DFF1"
        ]
    )

    fig_segment_sales.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    fig_segment_sales.update_layout(
        template="plotly_white",
        height=420
    )

    st.plotly_chart(
        fig_segment_sales,
        use_container_width=True
    )

with s2:
    fig_segment_profit = px.bar(
        segment,
        x="Segment",
        y="Total_Profit",
        color="Segment",
        title="Profit by Customer Segment",
        color_discrete_sequence=[
            "#17628F",
            "#4BA9D1",
            "#B6DFF1"
        ],
        labels={
            "Total_Profit": "Total Profit ($)"
        }
    )

    fig_segment_profit.update_layout(
        template="plotly_white",
        height=420,
        showlegend=False
    )

    st.plotly_chart(
        fig_segment_profit,
        use_container_width=True
    )

st.markdown("#### Segment Performance Details")

segment_display = segment.rename(
    columns={
        "Total_Sales": "Total Sales ($)",
        "Total_Profit": "Total Profit ($)",
        "Average_Discount": "Average Discount",
        "Total_Orders": "Orders"
    }
)

st.dataframe(
    segment_display.style.format({
        "Total Sales ($)": "${:,.2f}",
        "Total Profit ($)": "${:,.2f}",
        "Average Discount": "{:.2%}",
        "Profit Margin": "{:.2f}%"
    }),
    use_container_width=True,
    hide_index=True
)


# ---------------------------------------------------------
# 9. BUSINESS INSIGHTS
# ---------------------------------------------------------

st.markdown('<div class="section-divider"></div>',
            unsafe_allow_html=True)

st.header("04 | Business Insights & Recommendations")

st.caption(
    "Automatically generated insights based on "
    "the selected dataset filters."
)

category_profit = (
    filtered_df.groupby("Category")["Profit"].sum()
)

region_sales = (
    filtered_df.groupby("Region")["Sales"].sum()
)

top_category = category_profit.idxmax()
top_region = region_sales.idxmax()

top_segment = segment.loc[
    segment["Total_Profit"].idxmax()
]

loss_products = subcat[
    subcat["Total_Profit"] < 0
]

# Four insight cards
i1, i2 = st.columns(2)

with i1:
    st.markdown(f"""
    <div class="insight-card">
        <div class="gold-text">✦ TOP PERFORMING CATEGORY</div>
        <h2>{top_category}</h2>
        <p>Total Profit: <b>${category_profit[top_category]:,.2f}</b></p>
        <span class="small-caption">
        Category with the highest total profit.
        </span>
    </div>
    """, unsafe_allow_html=True)

with i2:
    st.markdown(f"""
    <div class="insight-card">
        <div class="gold-text">✦ LEADING SALES REGION</div>
        <h2>{top_region}</h2>
        <p>Total Sales: <b>${region_sales[top_region]:,.2f}</b></p>
        <span class="small-caption">
        Region with the highest sales contribution.
        </span>
    </div>
    """, unsafe_allow_html=True)

i3, i4 = st.columns(2)

with i3:
    st.markdown(f"""
    <div class="insight-card">
        <div class="gold-text">✦ MOST PROFITABLE SEGMENT</div>
        <h2>{top_segment['Segment']}</h2>
        <p>Total Profit:
        <b>${top_segment['Total_Profit']:,.2f}</b></p>
        <span class="small-caption">
        Customer segment with the highest profit.
        </span>
    </div>
    """, unsafe_allow_html=True)

with i4:
    st.markdown(f"""
    <div class="insight-card">
        <div class="gold-text">✦ AVERAGE DISCOUNT</div>
        <h2>{filtered_df['Discount'].mean():.2%}</h2>
        <p>Average discount across selected transactions.</p>
        <span class="small-caption">
        Discount level in the current analysis.
        </span>
    </div>
    """, unsafe_allow_html=True)


# ---------------------------------------------------------
# 10. AUTOMATIC RECOMMENDATIONS
# ---------------------------------------------------------

st.markdown("### 💡 Strategic Business Recommendations")

recommendations = []

if not loss_products.empty:
    names = ", ".join(
        loss_products["Sub-Category"].head(5).tolist()
    )

    recommendations.append(
        (
            "⚠️ Profitability Evaluation",
            f"Evaluate pricing, operating costs, and promotional "
            f"strategies for loss-making subcategories: {names}."
        )
    )
else:
    recommendations.append(
        (
            "✓ Positive Subcategory Performance",
            "No subcategory currently shows a negative total "
            "profit in the selected data."
        )
    )

if pd.notna(correlation) and correlation < -0.2:
    recommendations.append(
        (
            "📉 Discount Strategy",
            "The data shows a negative linear relationship "
            "between discount and profit. Review discount "
            "policies and their effect on profit margins."
        )
    )
elif pd.notna(correlation) and correlation > 0.2:
    recommendations.append(
        (
            "📈 Discount Strategy",
            "The data shows a positive linear relationship "
            "between discount and profit. Investigate which "
            "products and transactions contribute to this pattern."
        )
    )
else:
    recommendations.append(
        (
            "🔍 Discount Evaluation",
            "The linear relationship between discount and profit "
            "is weak or unavailable. Consider other factors "
            "such as product category, region, and customer segment."
        )
    )

recommendations.append(
    (
        "👥 Customer Strategy",
        f"Study the purchasing patterns of the "
        f"{top_segment['Segment']} segment, which currently "
        f"has the highest total profit."
    )
)

recommendations.append(
    (
        "🌎 Regional Strategy",
        f"Evaluate successful sales practices in {top_region} "
        f"and investigate whether similar approaches "
        f"can be applied to other regions."
    )
)

for title, description in recommendations:
    st.markdown(f"""
    <div class="insight-card">
        <b>{title}</b>
        <p>{description}</p>
    </div>
    """, unsafe_allow_html=True)


# ---------------------------------------------------------
# 11. DOWNLOAD ANALYSIS RESULTS
# ---------------------------------------------------------

st.markdown('<div class="section-divider"></div>',
            unsafe_allow_html=True)

st.subheader("📥 Export Analysis Results")

csv_data = subcat.to_csv(
    index=False
).encode("utf-8-sig")

st.download_button(
    label="Download Profit Analysis (CSV)",
    data=csv_data,
    file_name="SalesInsight_Profit_Analysis.csv",
    mime="text/csv"
)


# ---------------------------------------------------------
# 12. FOOTER
# ---------------------------------------------------------

st.markdown('<div class="section-divider"></div>',
            unsafe_allow_html=True)

st.markdown("""
<div style="text-align:center; padding:15px;">
    <div style="color:#B38B43; font-size:15px;">
        ✧ ✦ ✧
    </div>
    <h4 style="color:#194C75;">
        SALESINSIGHT
    </h4>
    <p style="font-size:12px; color:#7893AA;">
        Business Intelligence & Sales Analytics
        <br>
        Data Source: Sample Superstore Dataset
    </p>
</div>
""", unsafe_allow_html=True)
