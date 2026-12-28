import os
import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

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

iris = load_dataset("iris")
titanic = load_dataset("titanic")

st.sidebar.title("Pilih Dataset")
dataset_name = st.sidebar.selectbox("Dataset", ("Iris", "Titanic"))

st.title(f"Visualisasi Data ({dataset_name})")
df = iris if dataset_name == "Iris" else titanic

st.write("Dataframe:")
st.write(df)

st.sidebar.title("Pilih Jenis Visualisasi")
plot_type = st.sidebar.selectbox(
    "Jenis Visualisasi", ("Scatter Plot", "Bar Chart", "Line Plot", "Box Plot"))
st.sidebar.subheader(f"Pengaturan {plot_type}")

if plot_type == "Bar Chart":
    column = st.sidebar.selectbox("Kolom", df.columns)
    fig, ax = plt.subplots()
    sns.countplot(data=df, x=column, ax=ax)
    ax.set_title("Bar Chart")
    st.pyplot(fig)
else:
    x_axis = st.sidebar.selectbox("X Axis", df.columns)
    y_axis = st.sidebar.selectbox("Y Axis", df.select_dtypes("number").columns)
    data = df.dropna(subset=list({x_axis, y_axis}))

    if plot_type == "Scatter Plot":
        fig = px.scatter(data, x=x_axis, y=y_axis, title="Scatter Plot")
        st.plotly_chart(fig, width='stretch')
    else:
        fig, ax = plt.subplots()
        if plot_type == "Line Plot":
            sns.lineplot(data=data, x=x_axis, y=y_axis, ax=ax)
        else:
            sns.boxplot(data=data, x=x_axis, y=y_axis, ax=ax)
        ax.set_title(plot_type)
        st.pyplot(fig)
