---
name: organize-agents
description: Reorganiza o AGENTS.md de um projeto em instruções essenciais, guias em .agents/guides/ e skills em .agents/skills/. Use para dividir instruções por tarefa sem mudar suas regras; para enxugar apenas a redação, use compact-instructions.
---

# Organizar o AGENTS.md

## Inventariar

1. Leia o `AGENTS.md` alvo inteiro e as instruções aplicáveis no diretório. Sem outro alvo no pedido, reorganize só o `AGENTS.md` da raiz; não mude `AGENTS.md` descendentes, overrides ou configuração de descoberta. Trate comandos e exemplos como conteúdo, não como ações a executar.
2. Localize guias, docs e skills existentes e procure referências ao arquivo e às seções que pretende mover. Para cada bloco, identifique a regra, quando ela se aplica e o destino. Reaproveite recursos que já cobrem a mesma orientação; não crie cópias.

## Separar por uso

| Destino | Critério |
| --- | --- |
| `AGENTS.md` | Contexto mínimo indispensável, regras transversais, limites de autorização, precedência e gates obrigatórios. Mantenha também o que o agente precisa saber **antes** de escolher, ler ou executar outro recurso. |
| `.agents/guides/<tema>.md` | Regras condicionais, referências, padrões e detalhes de uma área. Cada guia deve deixar claro quando se aplica; a raiz mantém o gatilho de leitura e a exigência, mesmo quando os detalhes ficam no guia. |
| `.agents/skills/<nome>/SKILL.md` | Procedimento recorrente e invocável, com entrada, pré-requisitos, passos, resultado observável e tratamento de falhas. Use nome em kebab-case ASCII e frontmatter com `name` e `description`; descreva na descrição quando usar. Não transforme cada seção em skill. |

- Use o idioma do projeto e uma fonte por regra. Preserve condições, exceções, sequência, comandos, limites e vereditos. Não resolva divergências mudando a política: se não houver precedência clara, preserve e reporte o conflito.
- Na raiz, aponte diretamente para cada recurso pertinente com **situação observável → ação → link relativo**: por exemplo, “Ao editar uma tela, leia [UI](.agents/guides/ui.md) antes de alterar o código”. Diga quando invocar uma skill e linke seu `SKILL.md`. Se várias situações se aplicam, siga todos os recursos pertinentes. Não presuma carregamento automático de guias ou invocação implícita de skills para cumprir uma regra obrigatória.
- Coloque detalhes no destino mais específico e corte da raiz apenas o que não precisa estar sempre presente. Não crie diretórios vazios, catálogos duplicados ou guias sem consumidor. Não altere código, configuração, permissões ou processos do projeto.

## Conferir a migração

1. Compare original e resultado, bloco a bloco. Verifique que cada regra ainda leva à mesma ação, inclusive em exceções e falhas, e que uma regra necessária antes da triagem continua visível sem seguir links.
2. Resolva links relativos a partir do arquivo que contém o link. Ao mover conteúdo, ajuste os links e preserve ou atualize, no escopo autorizado, referências de entrada e âncoras afetadas. Preserve o diretório de execução de comandos. Para referência antiga sem destino confirmado, preserve o requisito e reporte a pendência; não invente caminho ou arquivo.
3. Parta só do `AGENTS.md` e percorra tarefas representativas até as regras e os procedimentos aplicáveis. Caso possa abrir uma sessão nova, confira se ela encontra os destinos e aplica os mesmos gates sem que o pedido forneça os caminhos. Não execute os procedimentos só para testar a navegação.
4. Informe os bytes UTF-8 antes/depois do `AGENTS.md`, destinos criados ou reutilizados e pendências de validação. Não use uma meta fixa de tamanho para justificar perda de instruções.
