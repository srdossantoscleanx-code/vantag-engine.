import streamlit as st
import requests

# Link oficial que geras-te no Make
MAKE_WEBHOOK_URL = "https://hook.eu1.make.com/kz12eqimbyx2qcp9mtmti8162104kng6"

st.set_page_config(page_title="VANTAG Engine v1.2", page_icon="📈")
st.title("🤖 VANTAG - Arbitrage Intelligence")

# Configurações para o mercado na Alemanha
st.sidebar.header("Definições")
taxa_iva = st.sidebar.slider("Impostos (IVA/Taxas)", 0.0, 0.40, 0.19) # 19% é o padrão na Alemanha

item = st.text_input("📦 Nome do Artigo")
preco_compra = st.number_input("💶 Preço Compra (€)", min_value=0.0)
preco_venda = st.number_input("📈 Preço Venda Mercado (€)", min_value=0.0)

if st.button("ANALISAR E NOTIFICAR HUAWEI"):
    lucro = preco_venda - preco_compra - (preco_venda * taxa_iva)
    margem = (lucro / preco_venda) * 100 if preco_venda > 0 else 0
    
    status = "✅ VIÁVEL" if lucro > 15 else "❌ MARGEM BAIXA"
    st.subheader(f"Resultado: {status}")
    st.metric("Lucro Líquido Est.", f"{lucro:.2f}€", f"{margem:.1f}%")
    
    # Enviar para o teu WhatsApp
    dados = {
        "item": item, 
        "lucro": f"{lucro:.2f}€", 
        "margem": f"{margem:.1f}%",
        "link_app": "https://vantag-engine.streamlit.app"
    }
    
    try:
        requests.post(MAKE_WEBHOOK_URL, json=dados)
        st.success("Dados enviados para o teu WhatsApp!")
    except:
        st.error("Erro na ligação ao Make.")
