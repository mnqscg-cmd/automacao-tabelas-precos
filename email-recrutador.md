# E-mail para o Recrutador — Entrega do Case Técnico

---

**Assunto:** Entrega — Case Técnico: Automação de Tabelas de Preços | [Seu nome]

---

Olá [Nome do recrutador], tudo bem?

Segue a entrega do case técnico de Analista de IA e Automação de Processos.

Para facilitar a avaliação, organizei a solução completa no GitHub:

**Repositório e Documentação:** [Link do GitHub]  

O que você encontra no repositório:

- `prototipo.py` — script Python que lê o PDF e gera a planilha estruturada
- `app.py` — interface Streamlit com upload drag-and-drop, processamento e download
- `tabela_precos_extraida.xlsx` — saída real gerada pelo protótipo (29 itens, 3 abas)
- `painel-estrategico.html` — painel estratégico completo: upload mensal por fornecedor, revisão humana com aprovação antes da publicação, benchmark e diretório de contatos
- `dashboard.html` — dashboard de extração com DS Novo Ambiente
- `apresentacao.html` — apresentação de 10 slides com discovery, arquitetura e protótipo
- `diagrama-arquitetura.html` — diagrama SVG do pipeline automatizado
- `discovery.md` — roteiro completo de entrevistas e métricas de baseline
- `README.md` — documentação orientada a negócio com impacto estimado

Um destaque técnico: o protótipo detectou automaticamente um erro no próprio PDF de exemplo — o item JAT-02 tinha Grade 2 (R$ 1.389,00) inconsistente com Grade 1 (R$ 12.950,00). Exatamente o tipo de erro que poderia passar despercebido em um processo manual. O sistema sinalizou, bloqueou a publicação e abriu a fila de revisão humana.

Fico à disposição para apresentar os detalhes técnicos e as decisões de arquitetura na próxima conversa.

Abraços,  
Monique Costa.

**Após o push**, ative o GitHub Pages:  
Settings → Pages → Branch: main → Save  
→ A `apresentacao.html` fica acessível como URL pública.
