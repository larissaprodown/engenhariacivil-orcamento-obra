import streamlit as st
import pandas as pd

st.title("Simulador de Custo de Construção")

# base simples de custos
dados = {
    "cidade": ["São Paulo","São Paulo","São Paulo"],
    "padrao": ["baixo","medio","alto"],
    "custo_m2": [1300,1700,2500]
}

df = pd.DataFrame(dados)

cidade = st.selectbox(
    "Cidade",
    df["cidade"].unique()
)

padrao = st.selectbox(
    "Padrão da obra",
    ["baixo","medio","alto"]
)

area = st.number_input(
    "Área da obra (m²)",
    min_value=30,
    max_value=1000,
    value=120
)

if st.button("Calcular orçamento"):

    linha = df[
        (df["cidade"] == cidade) &
        (df["padrao"] == padrao)
    ]

    custo_m2 = linha["custo_m2"].values[0]

    custo_total = area * custo_m2

    st.subheader("Resultado")

    st.write(f"Custo estimado por m²: R$ {custo_m2}")
    st.write(f"Custo total estimado: R$ {custo_total:,.2f}")