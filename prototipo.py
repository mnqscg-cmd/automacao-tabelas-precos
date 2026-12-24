"""
Protótipo — Extrator de Tabela de Preços em PDF
Case prático: Analista de IA e Automação de Processos | Novo Ambiente

Lê a tabela de preços de um fornecedor em PDF e gera uma planilha .xlsx
estruturada com colunas: código, produto, variação, medidas, categoria,
grade_1 ... couro, observações.

Dependências: pdfplumber, openpyxl
  pip install pdfplumber openpyxl
"""

import re
import sys
import pdfplumber
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

PDF_PATH = "tabela_precos.pdf"
XLSX_PATH = "tabela_precos_extraida.xlsx"

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def parse_preco(raw: str) -> str:
    """Normaliza um valor de preço extraído do PDF."""
    if raw is None:
        return ""
    raw = raw.strip()
    if raw in ("—", "-", ""):
        return "não disponível"
    if raw.lower() in ("sob consulta",):
        return "sob consulta"
    # Remove "R$" e espaços extras
    raw = re.sub(r"R\$\s*", "", raw).strip()
    return raw


# ---------------------------------------------------------------------------
# Extração — Estofados (páginas 2 e 3)
# ---------------------------------------------------------------------------

HEADER_PATTERN = re.compile(
    r"^(JAT|CAM|ING|ARO|IPE|PER|SEI)-\d+", re.MULTILINE
)

def extract_estofados(text: str) -> list[dict]:
    """
    Extrai produtos da seção Estofados (p.2-3).
    Formato: Código Produto Configuração Medidas Grade1 Grade2 Grade3 Grade4 Couro
    """
    rows = []
    lines = [l.strip() for l in text.splitlines() if l.strip()]

    # Filtra apenas linhas de dados (começam com código de produto)
    data_lines = [l for l in lines if re.match(r"^[A-Z]{2,5}-\d{2}", l)]

    for line in data_lines:
        # Separa tokens
        tokens = line.split()
        if not tokens:
            continue

        codigo = tokens[0]  # ex: JAT-01

        # Encontra o bloco de preços (5 últimos valores numéricos ou palavras especiais)
        # Os preços são os últimos 5 tokens no padrão X.XXX,XX ou "sob" "consulta" ou "—"
        prices = []
        remaining = tokens[1:]

        # Coleta preços do fim da linha
        price_buf = []
        for tok in reversed(remaining):
            tok_clean = tok.replace(".", "").replace(",", "")
            if re.match(r"^\d{3,}$", tok_clean) or tok in ("—", "consulta", "sob"):
                price_buf.insert(0, tok)
            else:
                break

        # "sob consulta" é dois tokens — merge se necessário
        merged_prices = []
        i = 0
        while i < len(price_buf):
            if price_buf[i] == "sob" and i + 1 < len(price_buf) and price_buf[i + 1] == "consulta":
                merged_prices.append("sob consulta")
                i += 2
            else:
                merged_prices.append(price_buf[i])
                i += 1

        # Preenche até 5 colunas de preço
        while len(merged_prices) < 5:
            merged_prices.insert(0, "")

        grades = merged_prices[-5:]  # Grade1, Grade2, Grade3, Grade4, Couro

        # Resto é: Produto Configuração Medidas
        desc_tokens = remaining[: len(remaining) - len(price_buf)]

        # Detecta medidas (padrão: dígitos × dígitos × dígitos ou Ø xx)
        medidas = ""
        medidas_idx = None
        for j, tok in enumerate(desc_tokens):
            if re.match(r"^\d+$", tok) and j + 2 < len(desc_tokens) and "×" in desc_tokens[j + 1]:
                medidas = " ".join(desc_tokens[j:])
                medidas_idx = j
                break
            if tok.startswith("Ø"):
                medidas = " ".join(desc_tokens[j:])
                medidas_idx = j
                break

        if medidas_idx is not None:
            desc_tokens = desc_tokens[:medidas_idx]

        # Produto é o primeiro token de desc, configuração é o resto
        produto = desc_tokens[0] if desc_tokens else ""
        configuracao = " ".join(desc_tokens[1:]) if len(desc_tokens) > 1 else ""

        rows.append({
            "codigo": codigo,
            "produto": produto,
            "configuracao": configuracao,
            "medidas": medidas,
            "categoria": "Estofados",
            "grade_1": parse_preco(grades[0]),
            "grade_2": parse_preco(grades[1]),
            "grade_3": parse_preco(grades[2]),
            "grade_4": parse_preco(grades[3]),
            "couro": parse_preco(grades[4]),
            "observacoes": "",
        })

    return rows


# ---------------------------------------------------------------------------
# Extração — Mesas, Cadeiras e Aparadores (página 4)
# ---------------------------------------------------------------------------

def extract_moveis_page4(text: str) -> list[dict]:
    """
    Extrai produtos da página 4 (layout de texto livre, não tabular).
    Cada produto tem código fixo e variações listadas em linhas.
    """
    rows = []

    # --- Mesa Basalto (BAS) ---
    bas_matches = re.findall(
        r"(BAS-\d+)\s*·\s*([\d\s×cm]+)\s*\n"
        r"((?:[^\n]+R\$[^\n]+\n?)+)",
        text,
    )
    for codigo, medidas, bloco in bas_matches:
        medidas = medidas.strip()
        for line in bloco.strip().splitlines():
            m = re.match(r"(.+?)\s+\.+\s*R\$\s*([\d.,]+)", line.strip())
            if m:
                rows.append({
                    "codigo": codigo,
                    "produto": "Mesa Basalto",
                    "configuracao": m.group(1).strip(),
                    "medidas": medidas,
                    "categoria": "Mesas",
                    "grade_1": "", "grade_2": "", "grade_3": "", "grade_4": "",
                    "couro": "",
                    "preco_unitario": m.group(2).strip(),
                    "observacoes": "",
                })

    # --- Mesa lateral Quartzo (QUA) ---
    qua_matches = re.findall(
        r"(QUA-\d+)\s*·\s*(Ø[\d\s×cm]+)\s*\n"
        r"((?:[^\n]+R\$[^\n]+\n?)+)",
        text,
    )
    for codigo, medidas, bloco in qua_matches:
        medidas = medidas.strip()
        for line in bloco.strip().splitlines():
            m = re.match(r"(.+?)\s+\.+\s*R\$\s*([\d.,]+)", line.strip())
            if m:
                rows.append({
                    "codigo": codigo,
                    "produto": "Mesa Lateral Quartzo",
                    "configuracao": m.group(1).strip(),
                    "medidas": medidas,
                    "categoria": "Mesas",
                    "grade_1": "", "grade_2": "", "grade_3": "", "grade_4": "",
                    "couro": "",
                    "preco_unitario": m.group(2).strip(),
                    "observacoes": "",
                })

    # --- Cadeira Sálvia (SAL) ---
    sal_matches = re.findall(
        r"(SAL-\d+)\s*·\s*([\d\s×cm]+)\s*\n"
        r"((?:[^\n]+R\$[^\n]+\n?)+)",
        text,
    )
    for codigo, medidas, bloco in sal_matches:
        medidas = medidas.strip()
        for line in bloco.strip().splitlines():
            m = re.match(r"(.+?)\s+\.+\s*R\$\s*([\d.,]+)", line.strip())
            if m:
                rows.append({
                    "codigo": codigo,
                    "produto": "Cadeira Sálvia",
                    "configuracao": m.group(1).strip(),
                    "medidas": medidas,
                    "categoria": "Cadeiras",
                    "grade_1": "", "grade_2": "", "grade_3": "", "grade_4": "",
                    "couro": "",
                    "preco_unitario": m.group(2).strip(),
                    "observacoes": "",
                })

    # --- Banqueta Alecrim (ALE) ---
    ale_matches = re.findall(
        r"(ALE-\d+)\s*·[^\n]+\n"
        r"((?:[^\n]+R\$[^\n]+\n?)+)",
        text,
    )
    for codigo, bloco in ale_matches:
        height = "65 cm" if "65" in codigo or "ALE-65" in codigo else "75 cm"
        for line in bloco.strip().splitlines():
            m = re.match(r"(.+?)\s+\.+\s*R\$\s*([\d.,]+)(?:\s*R\$\s*([\d.,]+))?", line.strip())
            if m:
                preco = m.group(3) if m.group(3) else m.group(2)
                obs = f"Promoção: R$ {m.group(2)}" if m.group(3) else ""
                rows.append({
                    "codigo": codigo,
                    "produto": "Banqueta Alecrim",
                    "configuracao": m.group(1).strip(),
                    "medidas": height,
                    "categoria": "Banquetas",
                    "grade_1": "", "grade_2": "", "grade_3": "", "grade_4": "",
                    "couro": "",
                    "preco_unitario": preco.strip(),
                    "observacoes": obs,
                })

    # --- Aparador Ardósia (ARD) ---
    ard_matches = re.findall(
        r"(ARD-\d+)\s*·\s*([\d\s×cm]+)\s*\n"
        r"((?:[^\n]+R\$[^\n]+\n?)+)",
        text,
    )
    for codigo, medidas, bloco in ard_matches:
        medidas = medidas.strip()
        for line in bloco.strip().splitlines():
            m = re.match(r"(.+?)\s+\.+\s*(R\$\s*[\d.,]+|sob consulta)", line.strip())
            if m:
                preco_raw = m.group(2).strip()
                preco = re.sub(r"R\$\s*", "", preco_raw).strip()
                rows.append({
                    "codigo": codigo,
                    "produto": "Aparador Ardósia",
                    "configuracao": m.group(1).strip(),
                    "medidas": medidas,
                    "categoria": "Aparadores",
                    "grade_1": "", "grade_2": "", "grade_3": "", "grade_4": "",
                    "couro": "",
                    "preco_unitario": preco,
                    "observacoes": "",
                })

    return rows


# ---------------------------------------------------------------------------
# Correções declaradas no PDF (página 4)
# ---------------------------------------------------------------------------

CORRECOES = {
    # (codigo, campo): valor correto
    ("CAM-01", "couro"): "7.940,00",
}

def aplicar_correcoes(rows: list[dict]) -> list[dict]:
    for row in rows:
        key = (row["codigo"], "couro")
        if key in CORRECOES:
            row["couro"] = CORRECOES[key]
            row["observacoes"] = (
                (row.get("observacoes") or "") +
                " [CORRIGIDO conforme errata p.4]"
            ).strip()
    return rows


# ---------------------------------------------------------------------------
# Geração da planilha
# ---------------------------------------------------------------------------

COLUNAS_ESTOFADOS = [
    ("codigo",        "Código"),
    ("produto",       "Produto"),
    ("configuracao",  "Configuração / Variação"),
    ("medidas",       "Medidas (cm)"),
    ("categoria",     "Categoria"),
    ("grade_1",       "Grade 1 (R$)"),
    ("grade_2",       "Grade 2 (R$)"),
    ("grade_3",       "Grade 3 (R$)"),
    ("grade_4",       "Grade 4 (R$)"),
    ("couro",         "Couro (R$)"),
    ("observacoes",   "Observações"),
]

COLUNAS_MOVEIS = [
    ("codigo",        "Código"),
    ("produto",       "Produto"),
    ("configuracao",  "Configuração / Variação"),
    ("medidas",       "Medidas"),
    ("categoria",     "Categoria"),
    ("preco_unitario","Preço Unit. (R$)"),
    ("observacoes",   "Observações"),
]

COR_HEADER  = "1A3C5A"   # azul escuro
COR_HEADER2 = "2E6DA4"   # azul médio (aba 2)
COR_BRANCO  = "FFFFFF"
COR_ZEBRA   = "EEF4FB"
COR_CORR    = "FFF3CD"   # amarelo claro para linhas corrigidas


def estilo_header(cell, cor_hex: str):
    cell.font      = Font(bold=True, color=COR_BRANCO, size=10)
    cell.fill      = PatternFill("solid", fgColor=cor_hex)
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)


def estilo_dado(cell, zebra: bool, corrigido: bool = False):
    if corrigido:
        cell.fill = PatternFill("solid", fgColor=COR_CORR)
    elif zebra:
        cell.fill = PatternFill("solid", fgColor=COR_ZEBRA)
    cell.alignment = Alignment(vertical="center", wrap_text=False)
    thin = Side(style="thin", color="CCCCCC")
    cell.border = Border(bottom=thin)


def auto_width(ws, colunas, extra=4):
    for col_idx, (_, header) in enumerate(colunas, 1):
        max_len = len(header)
        for row in ws.iter_rows(min_row=2, min_col=col_idx, max_col=col_idx):
            for cell in row:
                if cell.value:
                    max_len = max(max_len, len(str(cell.value)))
        ws.column_dimensions[get_column_letter(col_idx)].width = min(max_len + extra, 40)


def escreve_aba(ws, colunas, dados, cor_header: str):
    # Header
    for col_idx, (_, label) in enumerate(colunas, 1):
        cell = ws.cell(row=1, column=col_idx, value=label)
        estilo_header(cell, cor_header)
    ws.row_dimensions[1].height = 30
    ws.freeze_panes = "A2"

    # Dados
    for row_idx, item in enumerate(dados, 2):
        zebra = row_idx % 2 == 0
        corrigido = "CORRIGIDO" in (item.get("observacoes") or "")
        for col_idx, (key, _) in enumerate(colunas, 1):
            val = item.get(key, "")
            cell = ws.cell(row=row_idx, column=col_idx, value=val)
            estilo_dado(cell, zebra, corrigido)

    auto_width(ws, colunas)


def gerar_xlsx_bytes(estofados: list[dict], moveis: list[dict]) -> bytes:
    """Gera o workbook em memória e retorna como bytes (uso pelo Streamlit)."""
    import io
    wb = _build_workbook(estofados, moveis)
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


def gerar_xlsx(estofados: list[dict], moveis: list[dict], path: str):
    wb = _build_workbook(estofados, moveis)
    wb.save(path)
    print(f"Planilha salva em: {path}")


def _build_workbook(estofados: list[dict], moveis: list[dict]):
    wb = openpyxl.Workbook()

    # Aba 1 — Estofados
    ws1 = wb.active
    ws1.title = "Estofados"
    escreve_aba(ws1, COLUNAS_ESTOFADOS, estofados, COR_HEADER)

    # Aba 2 — Mesas, Cadeiras, Aparadores
    ws2 = wb.create_sheet("Mesas, Cadeiras e Aparadores")
    escreve_aba(ws2, COLUNAS_MOVEIS, moveis, COR_HEADER2)

    # Aba 3 — Resumo / metadados
    ws3 = wb.create_sheet("Metadados")
    ws3["A1"] = "Campo"
    ws3["B1"] = "Valor"
    estilo_header(ws3["A1"], "555555")
    estilo_header(ws3["B1"], "555555")
    meta = [
        ("Fornecedor",         "Oficina Modelo Móveis"),
        ("Tabela nº",          "27"),
        ("Vigência",           "a partir de 04/01/2027"),
        ("Total estofados",    str(len(estofados))),
        ("Total outros móveis",str(len(moveis))),
        ("Total de registros", str(len(estofados) + len(moveis))),
        ("Fonte",              PDF_PATH),
        ("Extração por",       "prototipo.py — Case Novo Ambiente"),
    ]
    for r, (k, v) in enumerate(meta, 2):
        ws3.cell(row=r, column=1, value=k).font = Font(bold=True)
        ws3.cell(row=r, column=2, value=v)
    ws3.column_dimensions["A"].width = 25
    ws3.column_dimensions["B"].width = 40

    return wb


# ---------------------------------------------------------------------------
# API pública — usada pelo Streamlit (app.py)
# ---------------------------------------------------------------------------

def processar_pdf(pdf_source) -> dict:
    """
    Processa um PDF e retorna um dicionário com todos os dados extraídos.

    pdf_source: caminho (str) ou objeto file-like (BytesIO) do PDF.

    Retorna:
        {
          "estofados": list[dict],
          "moveis":    list[dict],
          "alertas":   list[str],
          "xlsx_bytes": bytes,
          "meta": {
            "total_estofados": int,
            "total_moveis":    int,
            "total":           int,
            "n_alertas":       int,
          }
        }
    """
    import io as _io

    with pdfplumber.open(pdf_source) as pdf:
        texto_p2 = pdf.pages[1].extract_text() or "" if len(pdf.pages) > 1 else ""
        texto_p3 = pdf.pages[2].extract_text() or "" if len(pdf.pages) > 2 else ""
        texto_p4 = pdf.pages[3].extract_text() or "" if len(pdf.pages) > 3 else ""

    texto_estofados = texto_p2 + "\n" + texto_p3
    estofados = extract_estofados(texto_estofados)
    estofados = aplicar_correcoes(estofados)
    moveis    = extract_moveis_page4(texto_p4)

    # Validação de consistência de preços
    alertas = []
    campos_grade = ("grade_1", "grade_2", "grade_3", "grade_4", "couro")
    for row in estofados:
        nums = {}
        for campo in campos_grade:
            val = row.get(campo, "")
            if val and val not in ("não disponível", "sob consulta", ""):
                try:
                    nums[campo] = float(val.replace(".", "").replace(",", "."))
                except ValueError:
                    pass
        pares = [(a, b) for a, b in zip(campos_grade, campos_grade[1:])
                 if a in nums and b in nums]
        for a, b in pares:
            if nums[b] < nums[a]:
                msg = (f"{row['codigo']} — {b} ({row[b]}) < {a} ({row[a]}) "
                       f"→ possível erro de OCR ou digitação")
                alertas.append(msg)
                row["observacoes"] = (
                    (row.get("observacoes") or "") +
                    f" [ALERTA: {b} suspeito — revisar]"
                ).strip()

    xlsx_bytes = gerar_xlsx_bytes(estofados, moveis)

    return {
        "estofados":  estofados,
        "moveis":     moveis,
        "alertas":    alertas,
        "xlsx_bytes": xlsx_bytes,
        "meta": {
            "total_estofados": len(estofados),
            "total_moveis":    len(moveis),
            "total":           len(estofados) + len(moveis),
            "n_alertas":       len(alertas),
        },
    }


# ---------------------------------------------------------------------------
# Main — CLI
# ---------------------------------------------------------------------------

def main():
    pdf_path = sys.argv[1] if len(sys.argv) > 1 else PDF_PATH
    xlsx_path = sys.argv[2] if len(sys.argv) > 2 else XLSX_PATH

    print(f"Lendo: {pdf_path}")
    with pdfplumber.open(pdf_path) as pdf:
        texto_p2 = pdf.pages[1].extract_text() or ""
        texto_p3 = pdf.pages[2].extract_text() or ""
        texto_p4 = pdf.pages[3].extract_text() or ""

    texto_estofados = texto_p2 + "\n" + texto_p3
    estofados = extract_estofados(texto_estofados)
    estofados = aplicar_correcoes(estofados)

    moveis = extract_moveis_page4(texto_p4)

    print(f"  Estofados extraídos:         {len(estofados)}")
    print(f"  Mesas/Cadeiras/Aparadores:   {len(moveis)}")
    print(f"  Total:                       {len(estofados) + len(moveis)}")

    # Validação: grades devem ser crescentes; flag quando não são
    alertas = []
    campos_grade = ("grade_1", "grade_2", "grade_3", "grade_4", "couro")
    for row in estofados:
        nums = {}
        for campo in campos_grade:
            val = row.get(campo, "")
            if val and val not in ("não disponível", "sob consulta", ""):
                try:
                    nums[campo] = float(val.replace(".", "").replace(",", "."))
                except ValueError:
                    pass

        pares = [(a, b) for a, b in zip(campos_grade, campos_grade[1:])
                 if a in nums and b in nums]
        for a, b in pares:
            if nums[b] < nums[a]:
                alertas.append(
                    f"  ALERTA: {row['codigo']} — {b} ({row[b]}) < {a} ({row[a]})"
                    f"  → possível erro de OCR ou digitação; revisar manualmente"
                )
                row["observacoes"] = (
                    (row.get("observacoes") or "") +
                    f" [ALERTA: {b} suspeito — revisar]"
                ).strip()

    if alertas:
        print("\nAlertas de validação (revisão humana recomendada):")
        for a in alertas:
            print(a)
    else:
        print("  Nenhum alerta de validação.")

    gerar_xlsx(estofados, moveis, xlsx_path)
    print("Concluído.")


if __name__ == "__main__":
    main()
