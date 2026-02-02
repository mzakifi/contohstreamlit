import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import time



@st.cache_data
def load_data():
    time.sleep(1)  
    data = pd.DataFrame({
        "Nama": ["A", "B", "C", "D", "E"],
        "Nilai": np.random.randint(60, 100, 5),
        "Kategori": ["X", "Y", "X", "Z", "Y"]
    })
    return data

@st.cache_resource
def load_model():
    class DummyModel:
        def predict(self, x):
            return x * 2  
    return DummyModel()


if "counter" not in st.session_state:
    st.session_state.counter = 0

if "page" not in st.session_state:
    st.session_state.page = "Home"


with st.sidebar:
    st.title("Menu")
    st.session_state.page = st.selectbox(
        "Pilih Halaman", 
        ["Home", "Data", "Chart", "Upload",]
    )
    st.write("---")
    st.write("Counter:")
    if st.button("Tambah Counter"):
        st.session_state.counter += 1
    st.write(f"Value counter: **{st.session_state.counter}**")

if st.session_state.page == "Home":
    st.title("Streamlit")
    st.success("Silakan pilih menu di sidebar.")

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Pengguna", 123)
    with col2:
        st.metric("Skor", 98)

    with st.expander("EXPANDER"):
        st.write("""
        - 1
        - 2
        - 3
        """)


elif st.session_state.page == "Data":
    st.title(" DataFrame & Table")

    df = load_data()
    st.write("### DataFrame:")
    st.dataframe(df)

    st.write("### Table (st.table):")
    st.table(df)

    pilihan = st.selectbox("Filter Kategori:", ["Semua"] + list(df["Kategori"].unique()))
    if pilihan != "Semua":
        df_filtered = df[df["Kategori"] == pilihan]
        st.write(df_filtered)
    else:
        st.write(df)

elif st.session_state.page == "Chart":
    st.title(" Chart")

    df = load_data()

    tab1, tab2, tab3 = st.tabs(["Histogram", "Line Chart", "Bar Chart"])

    with tab1:
        fig = px.histogram(df, x="Nilai")
        st.plotly_chart(fig, use_container_width=True)

    with tab2:
        fig = px.line(df, x="Nama", y="Nilai")
        st.plotly_chart(fig, use_container_width=True)

    with tab3:
        fig = px.bar(df, x="Nama", y="Nilai", color="Kategori")
        st.plotly_chart(fig, use_container_width=True)


elif st.session_state.page == "Upload":
    st.title("File Upload ")
    uploaded = st.file_uploader("Upload file CSV", type="csv")

    if uploaded:
        df = pd.read_csv(uploaded)
        st.success("File berhasil dibaca!")
        st.dataframe(df)

        st.write("Statistik:")
        st.write(df.describe())