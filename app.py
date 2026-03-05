import streamlit as st
import pandas as pd
from fpdf import FPDF


# -----------------------------
# Função para gerar PDF
# -----------------------------
def gerar_pdf(area, custo_m2, custo_total, estrutura, alvenaria, cobertura, instalacoes, acabamento, tipo_obra):

    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial", size=12)

    pdf.cell(200,10,"Orçamento de Obra", ln=True)

    pdf.cell(200,10,f"Tipo de obra: {tipo_obra}", ln=True)
    pdf.cell(200,10,f"Área: {area} m²", ln=True)
    pdf.cell(200,10,f"Custo por m²: R$ {custo_m2}", ln=True)
    pdf.cell(200,10,f"Custo total: R$ {custo_total:,.2f}", ln=True)

    pdf.cell(200,10," ", ln=True)
    pdf.cell(200,10,"Distribuição de custos:", ln=True)

    pdf.cell(200,10,f"Estrutura: R$ {estrutura:,.2f}", ln=True)
    pdf.cell(200,10,f"Alvenaria: R$ {alvenaria:,.2f}", ln=True)
    pdf.cell(200,10,f"Cobertura: R$ {cobertura:,.2f}", ln=True)
    pdf.cell(200,10,f"Instalações: R$ {instalacoes:,.2f}", ln=True)
    pdf.cell(200,10,f"Acabamento: R$ {acabamento:,.2f}", ln=True)

    arquivo = "orcamento_obra.pdf"
    pdf.output(arquivo)

    return arquivo


# -----------------------------
# Interface
# -----------------------------
st.title("Simulador de Custo de Construção")

# Base simples de custos por cidade e padrão
dados = {
    "cidade": [
        "São Paulo","São Paulo","São Paulo",
        "Campinas","Campinas","Campinas",
        "São Bernardo do Campo","São Bernardo do Campo","São Bernardo do Campo"
    ],
    "padrao": [
        "Baixo","Médio","Alto",
        "Baixo","Médio","Alto",
        "Baixo","Médio","Alto"
    ],
    "custo_m2": [
        1575,2100,2835,
        1500,1950,2600,
        1460,1950,2630
    ]
}

df = pd.DataFrame(dados)


cidade = st.selectbox(
    "Cidade",
    df["cidade"].unique()
)

padrao = st.selectbox(
    "Padrão da obra",
    ["Baixo","Médio","Alto"]
)

tipo_obra = st.selectbox(
    "Tipo de obra",
    [
        "Casa térrea",
        "Sobrado",
        "Prédio"
    ]
)

area = st.number_input(
    "Área da obra (m²)",
    min_value=30,
    max_value=1000,
    value=120
)


# -----------------------------
# Fatores por tipo de obra
# -----------------------------
fatores_tipo = {
    "Casa térrea": 1.00,
    "Sobrado": 1.10,
    "Prédio": 1.25
}


# -----------------------------
# Cálculo
# -----------------------------
if st.button("Calcular orçamento"):

    linha = df[
        (df["cidade"] == cidade) &
        (df["padrao"] == padrao)
    ]

    custo_m2 = linha["custo_m2"].values[0]

    fator = fatores_tipo[tipo_obra]

    custo_total = area * custo_m2 * fator


    st.subheader("Resultado")

    st.write(f"Cidade: {cidade}")
    st.write(f"Tipo de obra: {tipo_obra}")
    st.write(f"Custo estimado por m²: R$ {custo_m2}")
    st.write(f"Custo total estimado: R$ {custo_total:,.2f}")


    # -----------------------------
    # Breakdown por tipo de obra
    # -----------------------------
    if tipo_obra == "Casa térrea":
        estrutura = custo_total * 0.25
        alvenaria = custo_total * 0.15
        cobertura = custo_total * 0.10
        instalacoes = custo_total * 0.15
        acabamento = custo_total * 0.35

    elif tipo_obra == "Sobrado":
        estrutura = custo_total * 0.30
        alvenaria = custo_total * 0.15
        cobertura = custo_total * 0.08
        instalacoes = custo_total * 0.15
        acabamento = custo_total * 0.32

    elif tipo_obra == "Prédio":
        estrutura = custo_total * 0.35
        alvenaria = custo_total * 0.15
        cobertura = custo_total * 0.05
        instalacoes = custo_total * 0.20
        acabamento = custo_total * 0.25


    st.subheader("Distribuição do custo da obra")

    dados_tabela = {
        "Etapa": [
            "Estrutura",
            "Alvenaria",
            "Cobertura",
            "Instalações",
            "Acabamento"
        ],
        "Custo (R$)": [
            estrutura,
            alvenaria,
            cobertura,
            instalacoes,
            acabamento
        ]
    }

    tabela = pd.DataFrame(dados_tabela)

    st.table(tabela)

    st.bar_chart(tabela.set_index("Etapa"))


    # -----------------------------
    # Gerar PDF
    # -----------------------------
    arquivo_pdf = gerar_pdf(
        area,
        custo_m2,
        custo_total,
        estrutura,
        alvenaria,
        cobertura,
        instalacoes,
        acabamento,
        tipo_obra
    )

    with open(arquivo_pdf, "rb") as file:
        st.download_button(
            label="Baixar orçamento em PDF",
            data=file,
            file_name="orcamento_obra.pdf",
            mime="application/pdf"
        )
