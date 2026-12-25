# Roteiro de Apresentação — 20 Minutos
## Case: Automação de Tabelas de Preços | Novo Ambiente

---

## Regra de ouro

**Nunca leia o slide.** Cada slide é o pano de fundo do que você fala, não o script.
Fale para as pessoas. Use o slide como apoio visual, não como âncora.

---

## Minuto a minuto

### Slides 1–2 · O Problema · 2 min

**Fale assim:**
> "Vou começar com o problema — não com a solução. Porque entender o problema certo é metade do caminho."

> "Toda empresa que trabalha com múltiplos fornecedores tem alguma versão dessa dor: tabelas chegam em PDF, cada uma num formato diferente, e alguém precisa ler e digitar. O risco não é só lentidão — é que um erro de digitação entra no sistema sem nenhum aviso, e pode ficar lá durante semanas antes de alguém perceber."

**Ponto de impacto:** pause um segundo antes de dizer "sem nenhum aviso". Deixe a imagem assentar.

---

### Slides 3–4 · Discovery · 3 min

**Fale assim:**
> "Antes de escrever uma linha de código, eu precisava entender o processo real — não o que está no fluxograma, mas como as pessoas trabalham de verdade."

> "Eu desenhei um plano de discovery com quatro perfis de stakeholder. [aponte para a tabela] O que me interessa mais é a última coluna: a pergunta que revela mais. Porque a maioria das pessoas vai te falar o processo ideal. Você precisa perguntar o que elas mais temem errar."

> "O slide seguinte mostra o que medir antes de automatizar. Repare que todos os números são interrogações. Isso é proposital — essas interrogações se tornam os KPIs que provam o sucesso depois. Sem baseline, qualquer melhoria é anedota."

---

### Slides 5–6 · Arquitetura · 3 min

**Fale assim:**
> "O pipeline tem 6 etapas. As etapas 2 e 3 são IA. As etapas 1, 4 e 6 são automatizadas sem IA. A etapa 5 é humana — mas propositalmente."

> "O design mais importante aqui não é o que a IA faz — é o que ela não faz. [slide 6] A IA processa 90% ou mais dos itens sozinha. O humano entra nos 10% que realmente precisam de julgamento: variação de preço anormal, layout novo, decisão comercial. Isso não é uma limitação do sistema — é o design. Um sistema que nunca envolve humano não é produção-ready."

---

### Slide 7 · O Erro · 3 min — **momento mais importante da apresentação**

**Fale assim:**
> "Agora vou mostrar o resultado que mais me surpreendeu durante o desenvolvimento."

> "Rodei o protótipo no PDF de exemplo — o PDF que vocês forneceram. E o sistema encontrou um erro que eu não sabia que estava lá. Olhem o terminal." [aponte]

> "O item JAT-02 — Sofá Jatobá 3 lugares — tem Grade 2 com valor de R$ 1.389,00. Mas Grade 1 é R$ 12.950,00. Matematicamente impossível: Grade 2 não pode ser mais barata que Grade 1. O sistema flagrou isso imediatamente, bloqueou a publicação e abriu a fila de revisão humana."

> "Olhem o lado esquerdo da comparação: sem automação, esse valor entraria no sistema. Qualquer pedido do JAT-02 precificado naquela semana estaria errado. Com automação, o erro foi capturado antes de circular."

> "E tem mais — o sistema também identificou e aplicou automaticamente a errata da página 4 do PDF: a Poltrona Cambará tinha um preço de couro errado declarado pelo próprio fornecedor. O pipeline leu a seção 'Correções desta edição' e atualizou o valor sem intervenção humana."

**Pausa.** Deixe o ponto assentar. Não passe para o próximo slide imediatamente.

---

### Slide 8 · Protótipo + Interface · 2 min

**Fale assim:**
> "O protótipo tem três camadas. O script Python para integrar ao pipeline. Uma interface Streamlit para a equipe usar sem instalar nada. E um painel estratégico completo com upload mensal, revisão inline, benchmark de concorrência e diretório de fornecedores."

> "O comando é simples." [aponte] "Uma linha. Roda em segundos. Sem configuração de API — o núcleo funciona com bibliotecas abertas."

---

### Slide 9 · E outros fornecedores? · 2 min — **resposta proativa à pergunta mais provável**

**Fale assim:**
> "Eu sei que a próxima pergunta seria: 'e se chegar um PDF de um fornecedor que vocês nunca viram antes?'"

> "Essa é a pergunta certa, e eu prefiro responder antes de ser perguntado."

> "O protótipo usa regex para reconhecer os códigos da Oficina Modelo Móveis. Funciona perfeitamente para esse fornecedor. Mas quebra para qualquer outro. [aponte para o lado esquerdo] Isso é intencional numa prova de conceito."

> "A produção resolve isso com LLM. [aponte para o lado direito] O texto bruto do PDF entra, o LLM identifica os campos semanticamente — código, produto, preço — independente do layout. Novo fornecedor vira uma calibração de prompt uma única vez, não manutenção contínua de código."

---

### Slide 10 · Stack + LGPD · 1 min

**Fale assim:**
> "Uma linha sobre as decisões técnicas e uma sobre LGPD. Escolhi ferramentas abertas sem custo fixo para o protótipo, mas cada uma tem um substituto claro para produção. E embora dados de preço não sejam dados pessoais, o pipeline prevê mascaramento do CNPJ antes de qualquer envio a LLM externo — e log imutável de tudo."

---

### Slide 11 · Honestidade · 1 min — **diferencial de maturidade**

**Fale assim:**
> "Esse slide eu coloco com orgulho, não com desculpa. Protótipo e produto são entregas diferentes, e confundir os dois é o erro mais comum em projetos de automação."

> "O que está provado está comprovado em código rodando em dados reais. O que ainda precisa estar em produção está claramente listado. Essa distinção é o que separa uma prova de conceito de um compromisso ingênuo."

---

### Slide 12 · Roadmap · 1 min

> "Quatro semanas, cada uma com uma entrega tangível. Nenhuma semana é só reunião ou planejamento. Na semana 1 você já tem os KPIs reais. Na semana 4 você já está rodando em paralelo."

---

### Slide 13 · Encerramento + Perguntas para vocês · 2 min — **virar a dinâmica**

**Fale assim:**
> "Antes de responder as perguntas de vocês, eu tenho perguntas para vocês."

> "Essas não são perguntas de curiosidade — são as mesmas que eu precisaria fazer no discovery para transformar esse protótipo em produção. As respostas de vocês vão calibrar o escopo real do trabalho."

[Leia as 4 perguntas pausadamente, deixando espaço para eles responderem ou anotarem.]

> "Muito obrigado. Estou à disposição."

---

## Dicas para os 20 minutos

**Ritmo:** 7 slides em 10 minutos (problema + discovery + pipeline + erro). Esses são os mais importantes. Os 6 slides seguintes fluem mais rápido.

**O erro (slide 7) é seu momento.** Não tenha pressa. Se der para abrir o terminal ao vivo e rodar o comando, faça. O output real é mais convincente do que qualquer slide.

**Nunca diga "esse protótipo não está completo".** Diga "esse protótipo prova X — e Y é o passo seguinte". A diferença de framing é enorme.

**Se perguntarem sobre custo de LLM:** "GPT-4o custa cerca de $0.01 por 1.000 tokens. Um PDF de tabela de preços tem tipicamente 2.000–5.000 tokens. Custo de processamento por tabela: menos de R$ 0,30. Comparado com 2 horas de trabalho humano."

**Se perguntarem sobre tempo de implementação:** "Discovery + LLM + integração + piloto: 4 semanas. Com a equipe de TI envolvida na semana 3, possivelmente menos."

**Se perguntarem se você já fez isso antes:** "Não com esse volume e nesse contexto específico — mas os componentes individuais (extração de PDF, LLM parsing, workflows de aprovação) são tecnologias estabelecidas. O que esse case valida é que a integração funciona e que a validação automática detecta erros que escapariam do processo manual."
