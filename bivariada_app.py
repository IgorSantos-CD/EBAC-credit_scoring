import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(layout="wide")
st.title("Análise Descritiva Bivariada – Credit Scoring")

@st.cache_data
def load_data():
    return pd.read_feather("credit_scoring.ftr")

df = load_data()

variaveis = [c for c in df.columns if c not in ["index", "data_ref", "mau"]]

var = st.selectbox("Selecione a variável explicativa", variaveis)



if df[var].dtype == "object":
    tab = (
        df.groupby(var)["mau"]
        .agg(
            taxa_mau="mean",
            volume="count"
        )
        .sort_values("taxa_mau", ascending=False)
    )

    col1, col2 = st.columns([1, 2])

    with col1:
        st.subheader("Tabela")
        st.dataframe(tab)

    with col2:
        st.subheader("Gráfico")
        fig, ax = plt.subplots(figsize=(6, 4))
        tab["taxa_mau"].plot(kind="bar", ax=ax)
        ax.set_ylabel("Taxa de inadimplência")
        ax.tick_params(axis="x", rotation=45)
        ax.set_title(var)
        ax.tick_params(axis="x", rotation=45)
        st.pyplot(fig)
        plt.close(fig)
    

else:
    df["_bin"] = pd.qcut(df[var], q=10, duplicates="drop")

    tab = (
        df.groupby("_bin")["mau"]
        .agg(
            taxa_mau="mean",
            volume="count"
        )
    )

    col1, col2 = st.columns([1, 2])

    with col1:
        st.dataframe(tab)

    with col2:
        fig, ax = plt.subplots(figsize=(6, 4))
        tab["taxa_mau"].plot(ax=ax)
        ax.set_ylabel("Taxa de inadimplência")
        ax.tick_params(axis="x", rotation=45)
        ax.set_title(var)
        st.pyplot(fig)
        plt.close(fig)


