---
name: rfc
description: Cria RFCs como Google Docs a partir do `Template de RFC`, na pasta `RFCs/AAAA/MM` do Google Drive, com até 4 páginas, sem detalhes de implementação nem texto desnecessário, aprovadas por um revisor independente. Use para escrever, registrar ou propor uma RFC; spec, plano e arquitetura do workflow pertencem a `spec`, `plan` e `arch`.
---

# RFC

Escreva uma RFC curta que permita aos revisores aprovar ou rejeitar uma decisão. A entrega é um Google Doc copiado do template de RFC e guardado em `RFCs/AAAA/MM/` no Meu Drive do usuário. A skill não exige `.features`, plano ou validação do workflow e não altera código.

## Pré-requisitos

- Use os conectores Google Drive e Google Docs da sessão, conforme [RUNTIME.md](../../references/RUNTIME.md#equivalência-entre-runtimes). Sem eles, registre `blocked` com o conector ausente. Não entregue a RFC em Markdown, DOCX, PDF ou outro editor.
- Localize no Drive o Google Doc com título exato `Template de RFC` e a pasta `RFCs` na raiz do Meu Drive. Se faltar um deles ou houver mais de um candidato, pergunte ao usuário. Não recrie, não renomeie e não edite o template.

## Conteúdo

- Use somente fatos do pedido, dos materiais indicados e das decisões registradas. Não invente prazos, responsáveis ou números nem registre a falta deles.
- Descreva decisões, comportamento, responsabilidades, garantias e trade-offs. Componentes e tecnologias entram quando fazem parte da decisão. Para estado que sustenta uma garantia, como checkpoint, fila ou trava, diga onde fica, quem o altera, quando e como falhas e conflitos são tratados.
- Não inclua detalhes de implementação: código, comandos, identificadores de código ou de dados (arquivos, classes, funções, tabelas, colunas), chaves e valores de configuração, versões, passo a passo de deploy e backlog. Quando um detalhe sustentar a decisão, descreva o efeito dele. Números entram quando medem o problema, o custo, o volume ou uma garantia; limites e parâmetros de execução ficam fora.
- Corte texto desnecessário: introduções, repetições entre seções, justificativas óbvias e adjetivos sem dado. Cada frase precisa apoiar a decisão. Use frases com menos de 25 palavras e parágrafos de até 3 frases.
- Mantenha as seções do template, na ordem, sem criar outras. Seção sem conteúdo recebe uma frase que declare isso. Em questões em aberto, liste só decisões pendentes que mudam a proposta, sem repetir os metadados. Use listas para itens paralelos e as tabelas do template para alternativas e riscos.

## Criar o documento

1. Use a data local do usuário. Dentro de `RFCs`, localize ou crie a pasta do ano (`AAAA`) e, dentro dela, a do mês (`MM`, com dois dígitos). Pesquise antes de criar para não duplicar pastas. Se a pasta do mês já tiver documento com o mesmo título, pergunte antes de criar outro.
2. Copie o template para a pasta do mês com o título `RFC: <decisão em poucas palavras>`. Não crie documento vazio nem importe arquivo: estilos, cabeçalho e logotipo vêm do template.
3. Na cópia, substitua todo texto de exemplo: título, subtítulo com a decisão em uma frase, metadados e seções. Nos metadados, o autor é o usuário, os revisores são os indicados ou `A definir`, o status é `Rascunho` e a data segue `AAAA-MM-DD`. Mantenha os estilos nomeados e as tabelas do template, sem fontes, cores ou tamanhos manuais. Ajuste linhas de tabela e itens de lista ao conteúdo.
4. Antes de cada lote de edição, leia o documento e condicione o lote à revisão lida; lotes só de substituição de texto dispensam a condição. Calcule índices em unidades UTF-16 e aplique as edições do fim para o início.

## Verificar

1. Releia o documento e compare com o template: nenhum texto de exemplo pode restar, e o título do arquivo deve coincidir com o título da página.
2. Exporte para PDF e conte as páginas. Acima de 4, corte conteúdo e exporte de novo; não reduza fonte, margem ou espaçamento. Inspecione as páginas renderizadas: cabeçalho, tabelas e listas sem cortes ou sobreposições.
3. Releia o texto contra as regras de conteúdo e as fontes e corrija detalhes de implementação, frases dispensáveis, ideias repetidas entre seções e fatos sem fonte.

## Revisão independente

1. Delegue a revisão a um `reviewer` que não escreveu a RFC, em modo somente leitura, conforme [Delegação](../../references/RUNTIME.md#delegação) e [Papéis e modelos](../../references/RUNTIME.md#papéis-e-modelos). Envie o link do documento, a revisão lida, o pedido literal, as fontes e as regras de Conteúdo desta skill, sem conclusões, resumo da RFC ou veredito esperado.
2. O reviewer lê o documento e as fontes por conta própria, exporta o PDF e devolve `APPROVED` ou `FINDINGS`, com veredito por critério: fidelidade às fontes, sem fato inventado nem decisão omitida; detalhes de implementação; texto desnecessário e repetições; controle de estado; seções, estilos e texto de exemplo do template; até 4 páginas sem cortes na renderização. Cada achado cita o trecho, a regra e a fonte.
3. Corrija os achados no documento e devolva ao mesmo reviewer a nova revisão e o que mudou, até `APPROVED`. Leve ao usuário, com os dois argumentos, o achado de que discordar. Sem reviewer disponível ou após três rodadas sem aprovação, entregue a RFC como `blocked`, com os achados abertos. Não aprove a própria RFC.

## Entregar

Entregue o link do documento, a pasta `RFCs/AAAA/MM`, o número de páginas, as questões em aberto e o veredito do reviewer com a revisão aprovada. Não compartilhe o documento nem altere permissões sem pedido.
