import streamlit as st
import pandas as pd

# ------------------------------------------------------------
# Configuração inicial
# ------------------------------------------------------------
st.set_page_config(page_title="Brasil Mais Soberano", layout="wide")

# Header centralizado com bandeira (imagem) e sem "BR"
st.markdown(
    """
    <div style="text-align:center; margin-top:-6px;">
      <img src="https://cdnjs.cloudflare.com/ajax/libs/twemoji/14.0.2/72x72/1f1e7-1f1f7.png"
           alt="Bandeira do Brasil" width="48" height="48" style="vertical-align:middle;"/>
      <h1 style="margin:8px 0 0;">Brasil Mais Soberano</h1>
      <p style="margin:6px 0 16px; color:#555; font-size:0.95rem;">
        Informações oficiais, perguntas frequentes e simulador de elegibilidade
      </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ------------------------------------------------------------
# Tabs principais
# ------------------------------------------------------------
tab_faq, tab_elig, tab_refs = st.tabs(
    ["📌 Perguntas Frequentes", "✅ Simulador de Elegibilidade", "🔗 Materiais Oficiais"]
)

# ------------------------------------------------------------
# 📌 FAQ – Perguntas Frequentes
# ------------------------------------------------------------
with tab_faq:
    st.subheader("Perguntas Frequentes sobre o Programa")

    # 1) Objetivos
    with st.expander("Quais são os objetivos do Programa Brasil Mais Soberano?"):
        st.write("""
        - Apoiar exportadores impactados pelas tarifas adicionais impostas pelos EUA.  
        - Manutenção da atividade econômica e preservação de empregos.  
        - Modernização e adaptação produtiva.  
        - Diversificação de mercados internacionais.
        """)

    # 2) Programas de apoio
    with st.expander("Quais programas de apoio estão disponíveis?"):
        st.write("""
        1. **BNDES Brasil Soberano** – crédito de longo prazo com **taxas fixas incentivadas** (Públicos 1 e 2).  
        2. **Peac-FGI Solidário** – **garantias** para MPMEs dos Públicos 1 e 2.  
        3. **BNDES Emergencial Complementar** – crédito de longo prazo com **taxas variáveis** (Públicos 1, 2 e 3).
        """)

    # 3) Quem pode acessar
    with st.expander("Quem pode acessar os programas?"):
        st.write("""
        O público é dividido em 3 grupos:  
        - **Público 1**: exportações de bens da **tabela MDIC** para os EUA **≥ 20%** do faturamento (jul/24–jun/25).  
        - **Público 2**: exportações de bens da **tabela MDIC** para os EUA **de 5% a 20%** do faturamento.  
        - **Público 3**: exportadores (exceto Públicos 1 e 2) de bens afetados por **qualquer tarifa adicional** com valor positivo no período.
        """)

    # 4) Modalidades (com taxas)
    with st.expander("Quais são as principais modalidades de crédito e suas taxas?"):
        st.write("""
        **No Programa BNDES Brasil Soberano (taxas fixas):**  
        - **Investimento**: até **R$ 150 milhões**, prazo até **10 anos**, carência até **2 anos**, **taxa até 6,1% a.a.**  
        - **Bens de Capital**: até **R$ 150 milhões**, prazo até **5 anos**, carência até **1 ano**, **taxa até 7,2% a.a.**

        **Giro (taxas e prazos de referência):**  
        - **Giro Emergencial**: até **R$ 200 milhões**, prazo até **5 anos**, carência até **1 ano**  
          • **MPME:** **até 9,2% a.a.**  • **Grandes:** **até 10,4% a.a.**  
        - **Giro Diversificação**: até **R$ 200 milhões**, prazo até **5 anos**, carência até **1 ano**  
          • **MPME:** **até 7,1% a.a.**  • **Grandes:** **até 8,2% a.a.**  
          • Exige **comprovação de exportações** (valor FOB em US$) iguais ao crédito contratado, **sem destino EUA**.
        """)

    # 5) Compromissos
    with st.expander("Quais compromissos a empresa deve assumir?"):
        st.write("""
        - **Manutenção do nível de empregos**  
          • O compromisso é verificado por **estabelecimento** indicado no contrato.  
          • A referência inicial é a **média** do número de empregados entre **julho/2024 e junho/2025** (dados do **eSocial/MTE**).  
          • A referência final é a **média** entre o **5º e o 16º mês** após a contratação.  
          • **Descumprimento**: perda do benefício da taxa do Programa; os encargos passam a ser **equivalentes à Selic**, **retroativamente**.

        - **Restrições na distribuição de dividendos (apoio direto; durante carência)**  
          • Não distribuir **dividendos** e **juros sobre capital próprio** **acima do mínimo obrigatório**.  
          • Não distribuir **lucros/dividendos** ou **JCP** acumulados em **reserva**.  
          • Não **reduzir capital social**.  
          • Não **pagar mútuos** a acionistas ou empresas do grupo.  
          • A limitação de dividendos se estende ao **exercício subsequente** ao término da carência (ou ao da contratação, se não houver carência).

        - **Comprovação de exportações (Giro Diversificação)**  
          • Ao final do prazo, comprovar **exportações FOB (US$)** em valor **igual ao crédito contratado**.  
          • Os bens para comprovação devem ser os **afetados pela tarifa adicional máxima** (quando aplicável/credenciados) e **não** podem ter como destino os **Estados Unidos**.
        """)

# ------------------------------------------------------------
# ✅ Simulador de Elegibilidade
# ------------------------------------------------------------
with tab_elig:
    st.subheader("Simulador de Elegibilidade")

    col1, col2 = st.columns(2)
    with col1:
        exportou = st.radio(
            "Realizou exportações para os EUA (jul/2024 a jun/2025) de bens afetados por tarifas adicionais?",
            ["Sim", "Não"],
            horizontal=True,
        )
    with col2:
        ncm_afetado = st.radio(
            "O NCM exportado foi afetado pelo aumento das tarifas?",
            ["Sim", "Não", "Não sei"],
            horizontal=True,
        )

    faturamento = st.number_input(
        "Faturamento bruto do período (jul/2024 a jun/2025) – R$",
        min_value=0.0, step=1000.0, format="%.2f"
    )
    exp_afetadas = st.number_input(
        "Valor das exportações afetadas para os EUA – R$",
        min_value=0.0, step=1000.0, format="%.2f"
    )

    elig_btn = st.button("Verificar Elegibilidade")

    if elig_btn:
        if exportou == "Não":
            st.error("❌ Não elegível ao **BNDES Emergencial Complementar – Exportação**. Avalie outras soluções do BNDES.")
        else:
            if faturamento == 0:
                st.warning("Informe o faturamento para calcular o percentual de impacto.")
            else:
                pct = (exp_afetadas / faturamento) * 100
                st.write(f"**% de impacto sobre o faturamento:** {pct:.2f}%")

                if pct >= 20:
                    st.success("✅ **≥ 20%**: Acesso a **todas as modalidades** do **BNDES Brasil Soberano** e ao **Peac-FGI Solidário**.")
                elif 5 <= pct < 20:
                    st.success("🟠 **5% a 20%**: Acesso à modalidade **Giro Diversificação** do **Brasil Soberano** e ao **Peac-FGI Solidário**.")
                else:
                    st.error("❌ **< 5%**: Não elegível ao **Brasil Soberano** nem ao **Peac-FGI**. Avalie outras soluções do BNDES.")

                if ncm_afetado in ["Não", "Não sei"]:
                    st.info("ℹ️ A elegibilidade final está condicionada ao **NCM estar listado como afetado pelas tarifas adicionais**.")

        st.caption(
            "Observações: Compromissos adicionais podem se aplicar (emprego, dividendos, comprovação de exportações), "
            "conforme a modalidade selecionada."
        )

# ------------------------------------------------------------
# 🔗 Materiais Oficiais
# ------------------------------------------------------------
with tab_refs:
    st.subheader("Materiais Oficiais")

    links = [
        ("Página oficial do BNDES – Brasil Mais Soberano", "https://www.bndes.gov.br/wps/portal/site/home/emergenciais/brasil-soberano/brasil-soberano/"),
        ("Vídeo: Passo a passo para checar elegibilidade do CNPJ", "https://www.bndes.gov.br/arquivos/videos/bndes-tarifaco-passo-a-passo.mp4"),
        ("Lista de instituições financeiras credenciadas", "https://www.bndes.gov.br/wps/wcm/connect/site/69d3da2a-92eb-4340-8d7d-f6b17ab4ceb9/Lista+Agentes+-+Brasil+Soberano_Por+Modalidade.pdf?MOD=AJPERES&CVID=pB4ih60/"),
        ("Programa BNDES Emergencial Complementar - Exportação", "https://www.bndes.gov.br/wps/portal/site/home/emergenciais/brasil-soberano/bndes-emergencial-complementar-exportacao/"),
        ("BNDES Brasil Soberano Crédito Emergencial", "https://www.bndes.gov.br/wps/portal/site/home/emergenciais/brasil-soberano/programa-brasil-soberano-credito-emergencial/")
    ]

    for label, url in links:
        st.markdown(f"- [{label}]({url})")
