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
| `n8n / Zapier` | Orquestração do pipeline (monitor de e-mail) |

---

## Impacto Estimado

Estimativas baseadas no processo descrito no case (a ser confirmado no discovery):

| Métrica | Hoje (manual) | Com automação | Ganho |
|---|---|---|---|
| Tempo por tabela | ~2–3 horas | ~2–5 minutos | **96% de redução** |
| Itens com revisão humana | 100% | < 10% | Foco no que importa |
| Rastreabilidade | Nenhuma | Log completo | Auditoria total |
| Erros de digitação | Silenciosos | Detectados automaticamente | Risco eliminado |

---

## Protótipo Funcional

O script `prototipo.py` lê o PDF de exemplo e gera a planilha estruturada:

```bash
pip install pdfplumber openpyxl
python prototipo.py tabela_precos.pdf tabela_precos_extraida.xlsx
```

**Resultado na saída:**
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

O protótipo já detectou um erro real no PDF de exemplo: `JAT-02` (Sofá Jatobá 3 lugares) tem Grade 2 com valor `R$ 1.389,00`, inconsistente com Grade 1 de `R$ 12.950,00`. Provável erro do fornecedor. O item foi sinalizado automaticamente na coluna Observações da planilha.

---

## Tratamento de Erros e Segurança (LGPD)

- **Errata declarada:** o protótipo lê a seção "Correções desta edição" do próprio PDF e aplica as correções automaticamente, registrando na coluna Observações.
- **Validação de consistência:** grades de preço devem ser crescentes. Qualquer inversão gera alerta automático e envia para fila de revisão humana.
- **LGPD:** dados de preço não são dados pessoais, mas o pipeline prevê mascaramento do CNPJ do fornecedor antes de enviar texto ao LLM externo.
- **Auditoria:** cada alteração de preço no sistema carrega timestamp, fonte (qual PDF) e, se houver revisão humana, o ID do aprovador.
- **Fallback:** qualquer PDF que o pipeline não consiga processar com confiança é roteado para revisão humana — nunca descartado silenciosamente.

---

## Arquivos

```
├── prototipo.py                  # Script de extração e geração de planilha
├── tabela_precos.pdf             # PDF de exemplo (Oficina Modelo Móveis — fictício)
├── tabela_precos_extraida.xlsx   # Saída gerada pelo protótipo
├── diagrama-arquitetura.html     # Diagrama SVG do pipeline (abre no browser)
├── apresentacao.html             # Apresentação de 10 slides (abre no browser)
├── discovery.md                  # Roteiro de discovery: stakeholders e métricas
└── README.md                     # Este arquivo
```

---

## Como Rodar

**Requisitos:** Python 3.9+

```bash
# Instalar dependências
pip install pdfplumber openpyxl

# Rodar o protótipo
python prototipo.py tabela_precos.pdf tabela_precos_extraida.xlsx

# Abrir apresentação
open apresentacao.html

# Abrir diagrama de arquitetura
open diagrama-arquitetura.html
```

---

## Próximos Passos para Produção

1. **Sem. 1:** Discovery — entrevistar stakeholders, coletar PDFs reais, mapear sistema de destino
2. **Sem. 2:** Expandir protótipo com LLM para layouts desconhecidos + critérios de fila humana
3. **Sem. 3:** Interface de revisão humana (Streamlit ou planilha compartilhada)
4. **Sem. 4:** Integração com ERP + piloto paralelo ao processo manual

---

> Documento fictício. Dados do PDF de exemplo não correspondem a nenhum fornecedor real.
> Case prático da Novo Ambiente · Dezembro 2026
