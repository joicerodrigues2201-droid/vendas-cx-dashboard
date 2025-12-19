import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Vendas + CX", layout="wide", page_icon="💰")

st.markdown("""
<h1 style='text-align:center'>💰 Dashboard Vendas + CX</h1>
<p style='text-align:center'>Pipeline simplificado para demonstração em entrevistas</p>
""", unsafe_allow_html=True)

@st.cache_data
def carregar_dados():
    deals = pd.DataFrame({
        "Deal ID": ["D001", "D002", "D003"],
        "Cliente": ["Empresa ABC", "Tech Solutions", "Startup X"],
        "Valor ARR": [120000, 80000, 45000],
        "Etapa": ["Proposta", "Qualificação", "Descoberta"],
        "Probabilidade %": [75, 40, 20],
        "Vendedor": ["Você", "João", "Maria"]
    })
    cx = pd.DataFrame({
        "Cliente": ["Empresa ABC", "Tech Solutions"],
        "CSAT": [9.0, 7.5],
        "Health Score": ["🟢 Verde", "🟡 Amarelo"]
    })
    return deals, cx

deals, cx = carregar_dados()

st.sidebar.title("📊 Menu")
pagina = st.sidebar.radio("Navegar:", ["🏠 Dashboard", "💼 Pipeline", "👥 CX"])

if pagina == "🏠 Dashboard":
    st.header("📊 Visão Geral")
    col1, col2, col3 = st.columns(3)
    with col1:
        total = deals["Valor ARR"].sum()
        st.metric("Pipeline (ARR)", f"R$ {total:,}")
    with col2:
        st.metric("Propostas", int((deals["Etapa"] == "Proposta").sum()))
    with col3:
        csat = cx["CSAT"].mean()
        st.metric("CSAT médio", f"{csat:.1f}/10")

    col1, col2 = st.columns(2)
    with col1:
        fig = px.funnel(deals, x="Etapa", y="Valor ARR", title="Funil de vendas")
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        fig = px.bar(cx, x="Cliente", y="CSAT", color="Health Score",
                     title="CSAT por cliente")
        st.plotly_chart(fig, use_container_width=True)

elif pagina == "💼 Pipeline":
    st.header("💼 Pipeline de Vendas")
    st.dataframe(deals)

elif pagina == "👥 CX":
    st.header("👥 Customer Success")
    st.dataframe(cx)

st.markdown("<hr><p style='text-align:center; color:#666'>Dashboard de demonstração Vendas + CX</p>",
            unsafe_allow_html=True)
