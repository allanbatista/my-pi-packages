# Plano compacto

Leia somente ao criar/revisar um plano no perfil `compact` definido em `RUNTIME.md`. O manager registra a instrução literal em `user-instructions.md`; o autor escreve somente `plan.md`. Em autoria standalone, a skill plan também pode criar/acrescentar esse registro literal, sem alterar entradas anteriores.

Não crie documentos paralelos para reproduzir estas seções. Use fatos do fluxo afetado, sem varredura de dimensões não relacionadas. Se descobrir decisão material estrutural, retorne o motivo para promoção a `full`; nunca reduza o aceite para caber no perfil.

Em implementação autorizada, execute pode começar com pedido/autorização, resultado esperado, write set/owner e método real de prova, completando este registro e sua revisão aplicável depois de fazer funcionar. Plan ready, revisão documental e validator disponível não são gates de início; aceite final continua independente. Pipeline completo/suíte ampla somente antes do PR ready.

```markdown
# {Objetivo} — Plano

Workflow profile: compact
Profile rationale: {por que a mudança é localizada e não exige decisões estruturais}
Execution mode: direct | delegated
Execution rationale: {elegibilidade, produtor e ausência de edição concorrente}
Status: draft | ready | running | done | fail | blocked | ceiling
Updated: {timestamp}
User Instructions: ./user-instructions.md
Review: pending | approved | rejected | inconclusive
Review method: jev | independent | legacy
Review evidence: {revisão/inputs, checks diretos, consulta ou veredito | pending}
Correction checkpoint: 3
Correction budget: {none | limite explícito e origem}
Corrections used: 0

## Contrato e escopo

- Pedido e autorização: {referência literal; limites e efeitos}
- Comportamento atual → esperado: {causa/fatos com fontes e resultado observável. Em correções, vincular a evidência da falha antes de alterar}
- História e regras: {Como <ator/sistema>, quero <ação>, para <objetivo>; condições pertinentes que mudam o resultado e fontes}
- Critérios de aceite: {R#/AC# verificáveis}
- Fora do escopo, riscos e reversão: {somente os pertinentes}
- Decisões materiais pendentes: {none | decisão que bloqueia}

## Execução

| Task / R# | Write set | Dependências/lote | Owner | Status | Evidência/aceite |
|---|---|---|---|---|---|
| T1 / R1 | {arquivos} | {none / B1} | {owner} | pending | pending |

## Ambiente e validação

- Ambiente existente: {root/branch, ferramentas, URL/portas, DB/schema, fixtures e outputs próprios aplicáveis}
- Preparação mínima: {passos, resultado esperado, custo/limite; nenhum se já disponível}
- Pré-requisitos/efeitos: {acesso e autorização necessários ao fluxo real; validator independente exigido no aceite final}

| V# / R#/AC# | Consumidor, entrada, ação e dados | Resultado esperado e efeitos proibidos | Teste e ação sobre a cobertura existente | Camada, propósito do E2E, asserções e defeito detectável | Status | Resultado observado, evidência e inputs | Validator |
|---|---|---|---|---|---|---|---|
| V1 / R1/AC1 | {quem usa, estado inicial concreto e passos} | {valores/efeitos fundamentados na regra} | {path/nome existente ou proposto; reutilizar/fortalecer/acrescentar} | {unitário/integração/E2E; funcional e/ou aceitação BDD com AC# no E2E; comparação e erro que ela detecta} | pending | pending | pending |

Cubra cada uso do pedido até o efeito final na mesma execução. Quando a atualização de um ambiente existente for aplicável, registre no V# o estado anterior, os comandos de atualização, a primeira utilização e os dados a preservar. Para aplicabilidade, evidência e reutilização, siga RUNTIME. O `pass` exige aceite independente. Aplique a formulação e a rubrica de cobertura de [validation](../skills/validation/SKILL.md) nesta matriz. Exemplos agrupados precisam de resultados individuais identificáveis.

## Tempo e correções

| Etapa | Início | Fim | Duração observada | Rodada / causa / próximo passo |
|---|---|---|---|---|
| {planejamento/preparação/implementação/testes/revisão} | {timestamp} | {timestamp/pending} | {duração/pending} | {none / rodada e achado} |

## Retomada

- Próxima ação/owner: {ação ou none}
- Blockers: {none ou motivo exato}
- Resultado final: {critérios comprovados + veredito independente cobrindo o objetivo | pending}
```

## Rubrica documental

Aplique [artifact-review.md](../skills/jev/references/artifact-review.md): confira diretamente elegibilidade, autorização, fontes, paths/write sets, dependências e orçamento. Em uma requisição, julgue aderência ao pedido, cobertura do contrato, proporcionalidade do preparo e suficiência do roteiro V# para observar o resultado final. Decisão material ausente ou expansão não autorizada bloqueia o plano, independentemente de JEV.

O manager persiste aprovação da revisão conferida sem retorno administrativo ao autor. O validator da execução confere cada task/V# e o objetivo final; a aprovação do roteiro não aprova produto ou testes ainda não executados.
