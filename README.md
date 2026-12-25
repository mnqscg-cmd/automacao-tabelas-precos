# Automação de Tabelas de Preços com IA

> Case prático — Analista de IA e Automação de Processos | Novo Ambiente

---

## O Problema

Todo mês chegam tabelas de preços de fornecedores em PDF — cada uma em um formato diferente.
Hoje alguém confere manualmente e digita os preços em um sistema. Esse processo é:

- **Lento:** horas de trabalho por ciclo, que crescem com o volume
- **Arriscado:** um erro de digitação entra no sistema sem aviso e afeta pedidos e margens
- **Difícil de auditar:** não há rastreabilidade de quem alterou o quê e quando

---

## A Solução e Arquitetura

Pipeline automatizado que lê os PDFs, extrai os dados com IA, valida por regras de negócio e só aciona um humano nas exceções (meta: < 10% dos itens).

```mermaid
flowchart LR
    A[Fornecedor\nE-mail / Drive] -->|PDF| B[Monitor\nAUTO]
    B --> C[Extração\npdfplumber + OCR\nIA]
    B --> D[Parsing\nLLM Claude/GPT\nIA]
    C --> E[Validação\nRegras de negócio\nAUTO]
    D --> E
    E -->|≥ 90% OK| F[(ERP / Sistema\nde Compras)]
    E -->|< 10% exceções| G[Revisão Humana\nInterface simples]
    G -->|aprovado| F
    E --> H[Planilha .xlsx\n+ Log auditoria]
```

**Onde entra a IA:**
- `pdfplumber` + Tesseract OCR: extração de texto de PDFs nativos e digitalizados
- LLM (Claude / GPT-4o): parsing semântico de layouts variáveis → JSON estruturado

**Onde entra o humano:**
- Preço com variação > 30% vs. tabela anterior
- Layout desconhecido / OCR de baixa confiança
- Item novo sem código histórico
- Decisões comerciais (aceitar promoção, tratar errata conflitante)

---

## Stack Utilizada

| Ferramenta | Função |
|---|---|
| `pdfplumber` | Extração de texto e tabelas de PDFs nativos |
| `Tesseract OCR` | Leitura de PDFs digitalizados (imagem) |
| `Claude / GPT-4o` | Parsing semântico de layouts irregulares |
| `openpyxl` | Geração da planilha .xlsx estruturada |
| `Python + regex` | Validação por regras de negócio |
| `Streamlit` | Interface web de upload e revisão |
| `n8n / Zapier` | Orquestração do pipeline (monitor de e-mail) |

---

## Impacto Estimado

| Métrica | Hoje (manual) | Com automação | Ganho |
|---|---|---|---|
| Tempo por tabela | ~2–3 horas | ~2–5 minutos | **96% de redução** |
| Itens com revisão humana | 100% | < 10% | Foco no que importa |
| Rastreabilidade | Nenhuma | Log completo | Auditoria total |
| Erros de digitação | Silenciosos | Detectados automaticamente | Risco eliminado |

---

## Resultado Real do Protótipo

```bash
pip install -r requirements.txt
python prototipo.py tabela_precos.pdf tabela_precos_extraida.xlsx
```

```
Lendo: tabela_precos.pdf
  Estofados extraídos:         15
  Mesas/Cadeiras/Aparadores:   14
  Total:                       29

Alertas de validação (revisão humana recomendada):
  ALERTA: JAT-02 — grade_2 (1.389,00) < grade_1 (12.950,00)
  → possível erro de OCR ou digitação; revisar manualmente

Planilha salva em: tabela_precos_extraida.xlsx
```

O protótipo detectou um erro real no PDF: `JAT-02` tem Grade 2 = R$ 1.389,00, inconsistente com Grade 1 = R$ 12.950,00. Sinalizado automaticamente para revisão humana.

---

## Interface Streamlit

```bash
streamlit run app.py
# Acesse: http://localhost:8501
```

Para publicar: [share.streamlit.io](https://share.streamlit.io) → conectar este repositório → apontar `app.py`.

---

## Tratamento de Erros e Segurança (LGPD)

- **Errata declarada:** seção "Correções desta edição" do PDF é lida e aplicada automaticamente.
- **Validação de consistência:** grades de preço crescentes obrigatórias — inversão gera alerta.
- **LGPD:** CNPJ do fornecedor mascarado antes de enviar ao LLM externo.
- **Auditoria:** cada alteração carrega timestamp, fonte (PDF) e ID do aprovador.
- **Fallback:** PDF não processável com confiança → revisão humana, nunca descartado.

---

## Arquivos

```
├── prototipo.py                  # Pipeline CLI: pdfplumber → extração → validação → .xlsx
├── app.py                        # Interface Streamlit: upload, processamento, download
├── requirements.txt              # Dependências Python
├── tabela_precos.pdf             # PDF de exemplo (Oficina Modelo Móveis — fictício)
├── tabela_precos_extraida.xlsx   # Saída gerada pelo protótipo (29 itens, 3 abas)
├── painel-estrategico.html       # Painel estratégico completo (upload, revisão, benchmark, fornecedores)
├── dashboard.html                # Dashboard de extração com DS Novo Ambiente
├── diagrama-arquitetura.html     # Diagrama SVG do pipeline
├── apresentacao.html             # Apresentação de 10 slides
├── discovery.md                  # Roteiro de discovery: stakeholders e métricas
├── email-recrutador.md           # Template de e-mail para o recrutador
└── README.md                     # Este arquivo
```

---

## Como Rodar

```bash
# Dependências
pip install -r requirements.txt

# CLI — extrai o PDF e gera planilha
python prototipo.py tabela_precos.pdf tabela_precos_extraida.xlsx

# Interface web
streamlit run app.py

# Abrir os materiais visuais (macOS)
open painel-estrategico.html
open apresentacao.html
open diagrama-arquitetura.html
open dashboard.html
```

---

## Próximos Passos para Produção

1. **Sem. 1:** Discovery — stakeholders, PDFs reais, mapeamento do sistema de destino
2. **Sem. 2:** LLM para layouts desconhecidos + critérios de fila humana
3. **Sem. 3:** Interface de revisão humana (prototipada em `painel-estrategico.html`)
4. **Sem. 4:** Integração com ERP + piloto paralelo ao processo manual

---

> PDF de exemplo fictício — não corresponde a nenhum fornecedor real.  
> Case prático da Novo Ambiente · Dezembro 2026
