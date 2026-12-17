#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:35
# Distributed under terms of the MIT license.

"""

"""
import streamlit as st
import plotly.express as px
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Blue Theme Styling
st.markdown("""
<style>

/* Background utama */
.stApp {
    background-color: #F4F8FF;
    color: #1E3A5F;
}

/* Header */
[data-testid="stHeader"] {
    background-color: #F4F8FF;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #E3EEFF;
}

/* Judul dan subjudul */
h1, h2, h3 {
    color: #174A85 !important;
}

/* Teks */
.stMarkdown, p, label {
    color: #263F5B;
}

/* Tombol */
.stButton > button,
.stDownloadButton > button {
    background-color: #2563EB;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 8px 18px;
    font-weight: 600;
}

/* Efek saat tombol diarahkan */
.stButton > button:hover,
.stDownloadButton > button:hover {
    background-color: #174A85;
    color: white;
    border: none;
}

/* Kotak metric */
[data-testid="stMetric"] {
    background-color: #E5EFFF;
    border: 1px solid #C5D9F5;
    padding: 15px;
    border-radius: 12px;
}

/* Tabel dataset */
[data-testid="stDataFrame"] {
    border: 1px solid #C5D9F5;
    border-radius: 8px;
}

/* Background sidebar */
[data-testid="stSidebar"] {
    background-color: #EFF6FF;
}

/* Tulisan sidebar */
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #1E3A8A !important;
}

/* Judul Filter Data */
[data-testid="stSidebar"] h3 {
    font-weight: bold;
}

/* Kotak pilihan multiselect */
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #FFFFFF;
    border: 1px solid #93C5FD;
    border-radius: 8px;
}

/* SIDEBAR BACKGROUND */
[data-testid="stSidebar"],
[data-testid="stSidebar"] > div:first-child {
    background-color: #DBEAFE !important;
}

/* SIDEBAR CONTENT */
[data-testid="stSidebarContent"] {
    background-color: #DBEAFE !important;
}

/* TEXT SIDEBAR */
[data-testid="stSidebar"] * {
    color: #1E3A8A;
}

/* MULTISELECT BOX */
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border: 1px solid #93C5FD !important;
    border-radius: 8px;
}

/* SELECTED ITEM */
[data-testid="stSidebar"] [data-baseweb="tag"] {
    background-color: #BFDBFE !important;
}

</style>
""", unsafe_allow_html=True)

#tabel

def show_table(data):
    styled_data = (
        data.style
        .set_properties(**{
            'background-color': '#FFFFFF',
            'color': '#1E293B',
            'text-align': 'center',
            'border': '1px solid #BFDBFE'
        })
        .set_table_styles([
            {
                'selector': 'th',
                'props': [
                    ('background-color', '#BFDBFE'),
                    ('color', '#1E3A8A'),
                    ('font-weight', 'bold'),
                    ('text-align', 'center'),
                    ('padding', '12px')
                ]
            },
            {
                'selector': 'td',
                'props': [
                    ('background-color', '#EFF6FF'),
                    ('color', '#1E293B'),
                    ('padding', '10px')
                ]
            }
        ])
    )

    st.table(styled_data)
    

st.set_page_config(
    layout="wide",
    page_title="Superstore Dataset"
)

FILE_PATH = "Sample - Superstore.csv"

@st.cache_data
def load_data():
    return pd.read_csv(FILE_PATH, encoding='latin1')
    
df = load_data()

st.subheader("10 Data Teratas")
show_table(df.head(10))

st.subheader("10 Data Terbawah")
show_table(df.tail(10))

st.subheader("Pengecekan Data Kosong")

missing_data = df.isnull().sum().reset_index()
missing_data.columns = ["Nama Kolom", "Jumlah Data Kosong"]

show_table(missing_data)

st.subheader("Pengecekan Data Duplikat")

duplicate_data = pd.DataFrame({
    "Keterangan": ["Jumlah Data Duplikat"],
    "Jumlah": [df.duplicated().sum()]
})

show_table(duplicate_data)

st.markdown("""
<div style="
    background-color: #DBEAFE;
    color: #1E3A8A;
    padding: 12px;
    border-radius: 8px;
    border: 1px solid #93C5FD;
    font-weight: bold;
">
    Dataset tidak memiliki missing values dan data duplikat.
</div>
""", unsafe_allow_html=True)

#Filter kategori dan wilayah
st.sidebar.subheader("Filter Data")

kategori = st.sidebar.multiselect("Pilih Kategori:",
                                  options=df["Category"].unique(),
                                  default=df["Category"].unique()
                                 )

wilayah = st.sidebar.multiselect("Pilih Wilayah:",
                                 options=df["Region"].unique(),
                                 default=df["Region"].unique()
                                )

df_filter = df[
    (df["Category"].isin(kategori)) &
    (df["Region"].isin(wilayah))
    ]

st.write("Jumlah data hasil filter:", len(df_filter))

st.subheader("Data Filter")

if not df_filter.empty:
    show_table(df_filter.head(100))
    st.caption("Menampilkan maksimal 100 data pertama dari hasil filter.")
else:
    st.info("Tidak ada data yang sesuai dengan filter.")
    

    
#Fitur download dataset
st.subheader("Download Dataset")

csv = df_filter.to_csv(index=False).encode('utf-8')

st.download_button(
    label="Download Dataset CSV",
    data=csv,
    file_name="dataset_superstore.csv",
    mime="text/csv"
)

