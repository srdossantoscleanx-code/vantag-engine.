import streamlit as st

st.set_page_config(page_title="OSINT-Arbitrage Engine", layout="wide")

st.title("🛡️ OSINT-Arbitrage Engine v1.0")
st.subheader("Gestão de Arbitragem & Cota Social 2026")

# Painel de Controle de Custos
st.sidebar.header("Parâmetros de Operação")
tax_rate = st.sidebar.slider("Reserva Fiscal (IVA/IRS)", 0.10, 0.40, 0.23)
benefits_buffer = st.sidebar.slider("Fundo de Funcionários (Saúde/Férias)", 0.10, 0.50, 0.30)

col1, col2 = st.columns(2)

with col1:
    st.header("🛒 Entrada de Campo")
    item_name = st.text_input("Nome do Item (ex: Carhartt Jacket)")
    buy_price = st.number_input("Preço de Etiqueta (TK Maxx) €", min_value=0.0, step=1.0)
    market_price = st.number_input("Preço Real de Mercado (Vinted/eBay) €", min_value=0.0, step=1.0)

with col2:
    st.header("📊 Análise de Viabilidade")
    if buy_price > 0 and market_price > 0:
        # Lógica de Arbitragem
        platform_fees = market_price * 0.10
        shipping = 5.0
        gross_profit = market_price - platform_fees - shipping - buy_price
        
        # Divisão da "Pilhagem" de forma Legítima
        tax_reserve = gross_profit * tax_rate
        benefits_reserve = gross_profit * benefits_buffer
        final_rsi = gross_profit - tax_reserve - benefits_reserve
        
        # Display de Métricas
        st.metric("Lucro Líquido (RSI)", f"{final_rsi:.2f} €")
        st.info(f"🩺 **Fundo de Saúde/Férias:** {benefits_reserve:.2f} €")
        st.warning(f"🏛️ **Reserva Fiscal:** {tax_reserve:.2f} €")
        
        if final_rsi > (buy_price * 0.4):
            st.success("✅ DECISÃO: COMPRA PRIORITÁRIA")
        else:
            st.error("❌ DECISÃO: MARGEM INSUFICIENTE")
    else:
        st.write("Aguardando dados para calcular...")

