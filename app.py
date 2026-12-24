"""
app.py — Interface Streamlit para o Extrator de Tabelas de Preços
Case prático: Analista de IA e Automação de Processos | Novo Ambiente

Uso:
    streamlit run app.py

Dependências:
    pip install streamlit pdfplumber openpyxl pandas
"""

import io
import pandas as pd
import streamlit as st

from prototipo import processar_pdf

# ── Configuração da página ─────────────────────────────────────────────────
st.set_page_config(
    page_title="Extrator de Tabelas de Preços",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── CSS customizado (mantém identidade dark/profissional) ──────────────────
st.markdown("""
<style>
  /* Fundo geral */
  .stApp { background-color: #0f1011; color: #d0d6e0; }

  /* Cabeçalho */
  h1 { color: #f7f8f8 !important; font-size: 1.9rem !important; font-weight: 600 !important; }
  h2 { color: #f7f8f8 !important; font-size: 1.3rem !important; font-weight: 500 !important; }

  /* Texto de conteúdo — só onde não é botão */
  .stMarkdown p, .stText p, section[data-testid="stSidebar"] p,
  [data-testid="stVerticalBlock"] > div > div > div > p
    { color: #8a8f98; }

  /* Cards de métrica */
  [data-testid="metric-container"] {
    background: rgba(255,255,255,.03);
    border: 1px solid rgba(255,255,255,.08);
    border-radius: 10px;
    padding: 16px 20px;
  }
  [data-testid="metric-container"] label { color: #62666d !important; font-size: .75rem !important; }
  [data-testid="metric-container"] [data-testid="stMetricValue"] {
    color: #f7f8f8 !important; font-size: 2rem !important; font-weight: 500 !important;
  }

  /* Alerta box */
  .alerta-box {
    background: rgba(251,146,60,.07);
    border: 1px solid rgba(251,146,60,.3);
    border-radius: 8px;
    padding: 12px 16px;
    margin: 4px 0;
    color: #fb923c !important;
    font-size: .88rem;
    font-family: 'JetBrains Mono', monospace;
  }

  /* Botão primário */
  .stButton > button[kind="primary"] {
    background: #5e6ad2 !important;
    color: white !important;
    border: none !important;
    border-radius: 6px !important;
    font-weight: 500 !important;
  }
  .stButton > button[kind="primary"]:hover { background: #7170ff !important; }

  /* Upload area */
  [data-testid="stFileUploader"] {
    background: rgba(255,255,255,.02) !important;
    border: 1px dashed rgba(255,255,255,.12) !important;
    border-radius: 10px !important;
  }

  /* DataFrame */
  .stDataFrame { border: 1px solid rgba(255,255,255,.08); border-radius: 8px; }

  /* Tab ativa */
  .stTabs [data-baseweb="tab"][aria-selected="true"] {
    color: #7170ff !important;
    border-bottom-color: #7170ff !important;
  }

  /* Download button */
  .stDownloadButton > button {
    background: rgba(255,255,255,.04) !important;
    border: 1px solid rgba(255,255,255,.12) !important;
    color: #d0d6e0 !important;
    border-radius: 6px !important;
  }
</style>
<script>
  // Injeta regra de alto specificity após o Streamlit carregar
  (function fixButtonText() {
    const style = document.createElement("style");
    style.textContent = `
      button p, button span, button div { color: white !important; }
      .stButton button[kind="primary"] p { color: white !important; }
      .stDownloadButton button p { color: #d0d6e0 !important; }
    `;
    document.head.appendChild(style);
    // Re-injeta após re-renders do Streamlit
    setTimeout(fixButtonText, 1500);
  })();
</script>
""", unsafe_allow_html=True)


# ── Header ─────────────────────────────────────────────────────────────────
st.markdown("##### 📄 Case Prático · Novo Ambiente")
st.title("Extrator Inteligente de Tabelas de Preços")
st.markdown(
    "Faça upload do PDF do fornecedor. O pipeline extrai os dados, valida a consistência "
    "e gera uma planilha `.xlsx` pronta para importação."
)
st.divider()


# ── Upload ─────────────────────────────────────────────────────────────────
arquivo = st.file_uploader(
    "Arraste o PDF do fornecedor aqui",
    type=["pdf"],
    help="Aceita tabelas de preços em PDF nativo (texto selecionável).",
)

col_btn, col_info = st.columns([1, 4])
with col_btn:
    processar = st.button("🚀 Processar Tabela", type="primary", disabled=arquivo is None)
with col_info:
    if arquivo is None:
        st.caption("Nenhum arquivo selecionado.")
    else:
        st.caption(f"Arquivo: **{arquivo.name}** · {arquivo.size / 1024:.1f} KB")


# ── Pipeline ───────────────────────────────────────────────────────────────
if processar and arquivo is not None:
    with st.spinner("Extraindo dados e validando layout..."):
        try:
            pdf_bytes = io.BytesIO(arquivo.read())
            resultado = processar_pdf(pdf_bytes)
        except Exception as e:
            st.error(f"Erro ao processar o PDF: {e}")
            st.stop()

    meta      = resultado["meta"]
    estofados = resultado["estofados"]
    moveis    = resultado["moveis"]
    alertas   = resultado["alertas"]
    xlsx      = resultado["xlsx_bytes"]

    # ── Métricas ────────────────────────────────────────────────────────────
    st.markdown("### Resultado")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total de itens",   meta["total"])
    c2.metric("Estofados",        meta["total_estofados"])
    c3.metric("Mesas / Cadeiras / Aparadores", meta["total_moveis"])

    if meta["n_alertas"] > 0:
        c4.metric("⚠️ Alertas de validação", meta["n_alertas"], delta="revisão humana")
    else:
        c4.metric("✅ Alertas de validação", 0, delta="nenhum")

    st.divider()

    # ── Alertas ─────────────────────────────────────────────────────────────
    if alertas:
        st.markdown("### ⚠️ Itens para revisão humana")
        for a in alertas:
            st.markdown(f'<div class="alerta-box">⚠ {a}</div>', unsafe_allow_html=True)
        st.caption(
            "Estes itens foram sinalizados na coluna **Observações** da planilha. "
            "Confirme o valor correto com o fornecedor antes de importar."
        )
        st.divider()

    # ── Tabelas ─────────────────────────────────────────────────────────────
    st.markdown("### Dados extraídos")
    aba1, aba2, aba3 = st.tabs([
        f"🛋 Estofados ({meta['total_estofados']})",
        f"🪑 Mesas, Cadeiras e Aparadores ({meta['total_moveis']})",
        "ℹ️ Metadados",
    ])

    with aba1:
        df_est = pd.DataFrame(estofados).rename(columns={
            "codigo": "Código", "produto": "Produto",
            "configuracao": "Configuração / Variação", "medidas": "Medidas (cm)",
            "categoria": "Categoria", "grade_1": "Grade 1 (R$)",
            "grade_2": "Grade 2 (R$)", "grade_3": "Grade 3 (R$)",
            "grade_4": "Grade 4 (R$)", "couro": "Couro (R$)",
            "observacoes": "Observações",
        })
        # Destaca linhas com alerta em laranja
        def _highlight_alerta(row):
            cor = "background-color: rgba(251,146,60,.12);" if "ALERTA" in str(row.get("Observações","")) else ""
            return [cor] * len(row)
        st.dataframe(
            df_est.style.apply(_highlight_alerta, axis=1),
            use_container_width=True, height=420,
        )

    with aba2:
        df_mov = pd.DataFrame(moveis).rename(columns={
            "codigo": "Código", "produto": "Produto",
            "configuracao": "Configuração / Variação", "medidas": "Medidas",
            "categoria": "Categoria", "preco_unitario": "Preço Unit. (R$)",
            "observacoes": "Observações",
        })
        cols_show = [c for c in ["Código","Produto","Configuração / Variação","Medidas","Categoria","Preço Unit. (R$)","Observações"] if c in df_mov.columns]
        st.dataframe(df_mov[cols_show], use_container_width=True, height=420)

    with aba3:
        st.json({
            "fornecedor":    "Oficina Modelo Móveis",
            "tabela_numero": "27",
            "vigencia":      "a partir de 04/01/2027",
            "arquivo_fonte": arquivo.name,
            "total_itens":   meta["total"],
            "alertas_encontrados": meta["n_alertas"],
            "pipeline":      "pdfplumber + regras de validação",
        })

    # ── Download ─────────────────────────────────────────────────────────────
    st.divider()
    st.markdown("### Download")
    nome_saida = arquivo.name.replace(".pdf", "_extraida.xlsx")
    st.download_button(
        label="📥 Baixar Planilha (.xlsx)",
        data=xlsx,
        file_name=nome_saida,
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        help="Planilha com 3 abas: Estofados, Mesas/Cadeiras/Aparadores, Metadados",
    )
    st.caption(
        f"Arquivo gerado: **{nome_saida}** · "
        f"{meta['total']} itens · "
        f"{meta['n_alertas']} alerta(s) de validação"
    )

else:
    # ── Estado vazio ──────────────────────────────────────────────────────
    st.markdown("""
    **Como funciona:**

    1. Faça upload do PDF da tabela de preços do fornecedor
    2. Clique em **Processar Tabela**
    3. Veja os dados extraídos organizados por categoria
    4. Revise os alertas de validação (se houver)
    5. Baixe a planilha `.xlsx` estruturada

    ---

    **O que o pipeline detecta automaticamente:**
    - Extração de código, produto, variação e todos os preços por grade de tecido
    - Errata declarada no próprio PDF (correções são aplicadas automaticamente)
    - Inconsistências de preço entre grades (ex: Grade 2 menor que Grade 1)
    - Itens "sob consulta" ou fora de linha
    """)
