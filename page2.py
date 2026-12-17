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

