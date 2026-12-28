import os
import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

NAMA = "Atih Hidayatun"
NIM = "32602400111"

st.set_page_config(
    page_title=f"{NAMA} | {NIM} | Data Visualization Dashboard",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
.block-container { padding-top: 4rem; }
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #020617, #0f172a);
    padding: 18px;
}
section[data-testid="stSidebar"] h1 {
    color: #e5e7eb; font-size: 22px; font-weight: 700; margin-bottom: 20px;
}
section[data-testid="stSidebar"] label { color: #cbd5f5; font-weight: 600; }
section[data-testid="stSidebar"] .stSelectbox div[data-baseweb="select"] {
    background-color: #020617; border-radius: 12px;
    border: 1px solid #334155; color: white;
}
div[role="listbox"] { background-color: #020617; color: white; }
</style>
""", unsafe_allow_html=True)

st.markdown(f"""
<div style="background: rgba(0,0,0,0.35); padding: 14px 22px; border-radius: 14px;
            margin-bottom: 18px; width: fit-content;">
    <span style="color:white; font-size:16px;">
        <b>Nama:</b> {NAMA} &nbsp; | &nbsp; <b>NIM:</b> {NIM}
    </span>
</div>
""", unsafe_allow_html=True)

def load_dataset(nama):
    # Cari CSV di folder data/ atau di folder yang sama; kalau tidak ada, unduh
    for path in (f"data/{nama}.csv", f"{nama}.csv"):
        if os.path.exists(path):
            df = pd.read_csv(path)
            break
    else:
        return sns.load_dataset(nama)
    # Samakan urutan kategori dengan sns.load_dataset
    urutan = {
        "class": ["First", "Second", "Third"],
        "day": ["Thur", "Fri", "Sat", "Sun"],
        "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                  "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    }
    for kolom, kategori in urutan.items():
        if kolom in df.columns:
            nilai = df[kolom].str[:len(kategori[0])] if kolom == "month" else df[kolom]
            df[kolom] = pd.Categorical(nilai, categories=kategori, ordered=True)
    return df

datasets = {nama.title(): load_dataset(nama) for nama in ["tips", "iris", "titanic", "flights"]}

st.sidebar.title("🎛️ Dashboard Control")
dataset_name = st.sidebar.selectbox("Pilih Dataset", list(datasets.keys()))
plot_type = st.sidebar.selectbox("Jenis Visualisasi", ["Scatter Plot", "Bar Chart", "Line Plot"])

df = datasets[dataset_name]
numeric_cols = df.select_dtypes(include="number").columns.tolist()
x_col = st.sidebar.selectbox("X Axis", df.columns)
y_col = st.sidebar.selectbox("Y Axis (Numerik)", numeric_cols)

st.title("📊 Data Visualization Dashboard")
st.caption(f"Dataset aktif: **{dataset_name}**")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Data", len(df))
c2.metric("Rata-rata", f"{df[y_col].mean():.2f}")
c3.metric("Nilai Maks", f"{df[y_col].max():.2f}")
c4.metric("Nilai Min", f"{df[y_col].min():.2f}")
st.markdown("---")

# Buang baris kosong pada kolom yang dipakai
data = df.dropna(subset=list({x_col, y_col}))
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("📌 Matplotlib")
    fig, ax = plt.subplots()
    if plot_type == "Scatter Plot":
        ax.scatter(data[x_col], data[y_col])
    else:
        rata = data.groupby(x_col, observed=True)[y_col].mean()
        rata.plot(kind="bar" if plot_type == "Bar Chart" else "line", ax=ax)
    ax.set_title("Matplotlib Chart")
    st.pyplot(fig)

with col2:
    st.subheader("📌 Seaborn")
    fig, ax = plt.subplots()
    plot = {"Scatter Plot": sns.scatterplot, "Bar Chart": sns.barplot, "Line Plot": sns.lineplot}
    plot[plot_type](data=data, x=x_col, y=y_col, ax=ax)
    ax.set_title("Seaborn Chart")
    st.pyplot(fig)

with col3:
    st.subheader("📌 Plotly")
    if plot_type == "Scatter Plot":
        fig = px.scatter(data, x=x_col, y=y_col, color=x_col)
    elif plot_type == "Bar Chart":
        fig = px.bar(data, x=x_col, y=y_col, color=x_col)
    else:
        fig = px.line(data, x=x_col, y=y_col, markers=True)
    st.plotly_chart(fig, width='stretch')
