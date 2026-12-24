# E-mail para o Recrutador — Entrega do Case Técnico

---

**Assunto:** Entrega — Case Técnico: Automação de Tabelas de Preços | [Seu nome]

---

Olá [Nome do recrutador], tudo bem?

Segue a entrega do case técnico de Analista de IA e Automação de Processos.

Para facilitar a avaliação, organizei a solução completa no GitHub com todos os artefatos:

**Repositório e Documentação:** [Link do GitHub]
**Vídeo Demonstração (2 min):** [Link do Vídeo — opcional]

O que você encontra no repositório:

- `prototipo.py` — script Python que lê o PDF e gera a planilha estruturada
- `tabela_precos_extraida.xlsx` — saída real gerada pelo protótipo (29 itens, 3 abas)
- `apresentacao.html` — apresentação de 10 slides com discovery, arquitetura e protótipo
- `diagrama-arquitetura.html` — diagrama SVG do pipeline automatizado
- `discovery.md` — roteiro completo de entrevistas e métricas de baseline
- `README.md` — documentação orientada a negócio com impacto estimado

Um destaque técnico que vale mencionar: o protótipo detectou automaticamente um erro no próprio PDF de exemplo — o item JAT-02 tinha um valor de Grade 2 inconsistente com Grade 1 (R$ 1.389 vs R$ 12.950). Exatamente o tipo de erro que passaria invisível num processo manual.

Fico à disposição para apresentar os detalhes técnicos e as decisões de arquitetura na próxima conversa.

Abraços,
[Seu nome]

---

## Instruções para publicar no GitHub

1. Crie um repositório público no GitHub:
   - Acesse github.com → New repository
   - Nome sugerido: `automacao-tabelas-precos`
   - Descrição: "Case técnico: pipeline de extração de tabelas de preços em PDF com IA"
   - Marque como Public, sem inicializar com README (você vai subir o seu)

2. No terminal, dentro da pasta do projeto:

   cd /Users/mcosta/.hermes/cache/scratch/novo_ambiente_case
   git init
   git add .
   git commit -m "feat: protótipo de automação de tabelas de preços com IA"
   git branch -M main
   git remote add origin https://github.com/SEU_USUARIO/automacao-tabelas-precos.git
   git push -u origin main

3. No GitHub, vá em Settings → Pages e ative GitHub Pages apontando para a branch main
   — assim a apresentacao.html fica acessível como URL pública para enviar ao recrutador.
