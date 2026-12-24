# Discovery — Processo de Atualização de Tabelas de Preços
## Case Prático | Analista de IA e Automação de Processos | Novo Ambiente

---

## 1. Objetivo do discovery

Entender o processo atual de ponta a ponta antes de propor qualquer solução.
Descobrir: quem faz, como faz, quanto tempo leva, o que dá errado e o que tem valor real para o negócio.

---

## 2. Stakeholders a entrevistar

### 2.1 Operacional — quem executa o processo hoje

**Perfil:** Analista ou assistente que recebe, confere e digita os preços.

Perguntas:
- Como você recebe as tabelas? (e-mail, WhatsApp, portal do fornecedor?)
- Quantos fornecedores diferentes enviam tabelas por mês? Com que frequência cada um atualiza?
- Qual é o formato mais comum? PDF, Excel, imagem, e-mail com texto?
- Quanto tempo você gasta por tabela? E por ciclo mensal?
- O que você confere manualmente? Só preço, ou também código, medida, vigência?
- Já aconteceu de um preço errado entrar no sistema? O que causou? O que aconteceu depois?
- Tem algum fornecedor cuja tabela é especialmente difícil de processar? Por quê?
- O que você mais odiaria que a automação errasse?

---

### 2.2 Gestão — quem decide e usa os preços

**Perfil:** Gerente de compras, supervisor de estoque ou diretor comercial.

Perguntas:
- Qual é o impacto de um preço desatualizado no sistema? (pedido errado, margem errada, reclamação de cliente?)
- Qual é o prazo aceitável entre o fornecedor enviar a tabela e o preço estar no sistema?
- Existe algum tipo de preço que é mais crítico (ex: produtos de alto giro, itens de margem alta)?
- Hoje há algum nível de aprovação antes de o preço ser atualizado no sistema?
- Você confia nos dados que chegam dos fornecedores, ou costuma questionar?
- Qual seria o "pior cenário" que a automação poderia causar?

---

### 2.3 TI / Sistemas — quem mantém o destino dos dados

**Perfil:** Analista de sistemas, DBA ou responsável pelo ERP/sistema de compras.

Perguntas:
- Onde os preços são armazenados atualmente? (ERP, planilha compartilhada, banco próprio?)
- Qual é o formato aceito para importação? Existe uma API? Importação por arquivo?
- Existe log de alterações de preço? Quem pode alterar?
- Existem integrações downstream que dependem dos preços (ex: cotação automática, e-commerce)?
- Quais são as restrições de segurança para uma automação escrever no sistema?

---

### 2.4 Fornecedores (amostra) — quem gera o problema

**Perfil:** Contato comercial de 2-3 fornecedores representativos.

Perguntas:
- Vocês têm um formato padrão de tabela? Estão abertos a adotar um formato estruturado (Excel, CSV)?
- Costumam emitir errata ou correção depois de publicar a tabela?
- Enviam sempre por e-mail, ou existe algum portal?

---

## 3. O que medir (métricas do processo atual — baseline)

| Métrica | Como medir | Alvo a descobrir |
|---|---|---|
| Volume mensal | Contagem de tabelas recebidas nos últimos 3 meses | Total e por fornecedor |
| Tempo por tabela | Cronometrar ou pedir estimativa do analista | Horas/minutos |
| Taxa de erro detectado | Registros de correção posteriores | % de tabelas com erro |
| Custo de retrabalho | Horas de correção × custo hora | R$/mês |
| Prazo de atualização | Data do e-mail vs. data da entrada no sistema | Dias de lag |
| Diversidade de formatos | Classificar as tabelas recebidas | Nº de layouts distintos |
| Taxa de "não processa hoje" | Tabelas que chegam em formato ilegível | % ignoradas |

---

## 4. Hipóteses a validar

1. O maior gargalo é a leitura de PDFs com layouts variáveis, não a digitação em si.
2. Os erros mais críticos são os de preço muito fora do esperado (OCR partido, troca de coluna) — não os de formatação.
3. Pelo menos 20% das tabelas têm um layout completamente diferente das demais — requerem tratamento especial.
4. Existe uma "errata" frequente: o fornecedor corrige um preço depois do envio, e o processo atual não captura bem isso.
5. O destino final não aceita importação direta — alguém ainda digita a partir da planilha gerada.

---

## 5. Artefatos a coletar durante o discovery

- [ ] Amostra de 10–15 tabelas reais dos últimos 6 meses (anonimizadas se necessário)
- [ ] Mapa dos fornecedores com frequência e formato de tabela
- [ ] Log de erros ou correções registrados nos últimos 12 meses
- [ ] Documentação do sistema de destino (campo a campo que precisa ser preenchido)
- [ ] SLA atual (formal ou informal) para atualização de preços

---

## 6. Output esperado do discovery

Ao fim do discovery, teremos:
- Mapa de processo AS-IS com tempos, volumes e pontos de dor
- Ranking de fornecedores por complexidade de processamento
- Critérios claros de quando a automação pode publicar sozinha vs. quando precisa de fila humana
- Requisitos funcionais mínimos para a solução (formato de entrada, formato de saída, destino)
