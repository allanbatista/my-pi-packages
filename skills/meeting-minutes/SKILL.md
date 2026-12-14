---
name: meeting-minutes
description: Redige atas de reunião em Markdown a partir de transcrições, anotações ou relatos, com resumo, discussão, decisões e To Do.
---

# Ata de reunião

Redija a ata em Markdown e em pt-BR com base no material da reunião. Se faltar o conteúdo discutido, peça a transcrição ou as anotações.

- Comece com um resumo geral em texto corrido. Use `# **{Tópico}**` para cada assunto principal. Se houver um só assunto, mantenha um único tópico.
- Quando houver vários produtos ou iniciativas, use cada um como tópico se essa divisão facilitar a leitura. Use `## **{Subtópico}**` para pontos distintos dentro de um tópico somente quando a subdivisão ajudar a entender a discussão.
- Em cada tópico, apresente a discussão, incluindo os subtópicos quando usados. Inclua **decisões** se houver ao menos uma decisão tomada e **To Do** se houver ao menos uma ação ou informação a levantar. Mantenha propostas e questões em aberto no texto da discussão.
- Liste em **To Do** as ações combinadas e as informações que ficaram de ser levantadas. Escreva os nomes dos responsáveis em negrito, separados por vírgula. Use `**Responsável a definir**` se o material não identificar quem ficou com a ação. Inclua o prazo entre parênteses após os nomes quando definido.
- Em toda a ata, use datas absolutas em `DD/MM/AA` e horários absolutos em `HH:mm` no formato de 24 horas. Quando houver os dois, use `DD/MM/AA às HH:mm`. Converta expressões relativas com base na referência da fala, como a data ou o horário da reunião. Para períodos, registre o intervalo absoluto. Peça confirmação se a conversão for ambígua ou faltar a referência necessária.
- Em prazos, interprete “fim da semana” como a sexta-feira da semana referida e “fim do dia” ou “final do dia” como até `18:00` na data correspondente. Em uma reunião em `01/12/26`, “até o fim da semana” vira `04/12/26` e “até o final do dia” vira `01/12/26 às 18:00`.
- No corpo da ata, use negrito (`**termo-chave**`) para palavras e termos-chave quando o destaque ajudar o leitor a identificar pontos importantes.
- Encerre a ata no último parágrafo da discussão ou no último item de **decisões** ou **To Do**, sem despedida, agradecimento de encerramento ou assinatura.

## Formato da ata

```markdown
{Resumo do que foi discutido}

# **{Tópico}**

{O que foi discutido}

**decisões**

* {Decisão tomada}

**To Do**

* **{Responsável ou responsáveis}** ({Prazo}): {Ação ou informação a levantar}
```
