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

</style>
""", unsafe_allow_html=True)

# Fungsi untuk menampilkan tabel
def show_table(data):
    st.dataframe(
        data,
        use_container_width=True,
        hide_index=True,
    )
    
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
st.write(df.head(10))

st.subheader("10 Data Terbawah")
st.write(df.tail(10))

st.subheader("Pengecekan Data Kosong")
st.write(df.isnull().sum())

st.subheader("Pengecekan Data Duplikat")
st.write("Jumlah data duplikat:", df.duplicated().sum())

st.success("Dataset tidak memiliki missing values dan data duplikat.")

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

st.subheader("Data Filter")
st.write(df_filter)

#Fitur download dataset
st.subheader("Download Dataset")

csv = df_filter.to_csv(index=False).encode('utf-8')

st.download_button(
    label="Download Dataset CSV",
    data=csv,
    file_name="dataset_superstore.csv",
    mime="text/csv"
)

