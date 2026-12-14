---
name: manifest
description: Orquestra planejamento compacto ou completo conforme o risco, com revisão documental via JEV. Use para criar, revisar ou retomar o planejamento; execução pertence a `execute`.
---

# Feature Manifest

## Runtime & Delegation

Leia `../../references/RUNTIME.md` para runtime, delegação, isolamento, reconciliação de estado e checkpoints.

O manager coordena spec, ux, arch e plan via children delegate; no full, o autor de plan também escreve validation.md. Validation só recebe autoria isolada quando houver lacuna específica. Use a ferramenta de delegação do runtime, sem invocações textuais entre skills. Use quando a coordenação de documentos for necessária; não é entrada obrigatória. A sessão raiz escolhe a próxima skill conforme RUNTIME.

Escopo: somente os documentos de workflow da feature — nunca produto, testes, configs, migrations ou arquivos fora da pasta da feature.

Sem achismo: investigue primeiro, cite evidência concreta e registre como blocker/pending toda premissa não confirmada por arquivo, comando, log, teste, browser ou resposta do usuário.

## Perfil e entrada

Selecione `compact` ou `full` pelos critérios de `../../references/RUNTIME.md` antes de criar documentos. Registre a instrução literal em `user-instructions.md`, preservando entradas anteriores.

- `compact`: se implementação já estiver autorizada e não houver decisão material pendente, a sessão raiz segue diretamente para execute com registro mínimo inline, priorizando fazer funcionar/provar; não imponha autoria/JEV prévios de rotina. Em pedido de planejamento, delegue somente plan e revise conforme `../../references/COMPACT_PLAN.md`. Não crie manifest/spec/UX/Arch/validation paralelos; complete registro/revisão aplicável após a prova, antes do aceite final.
- `full`: aplique o workflow abaixo. Artefatos existentes sem perfil mantêm esse modo. Migração de compacto para completo preserva registros e invalida apenas os critérios afetados.
- A fonte do progresso é plan; o manifesto completo é índice derivado. Divergência apenas de índice é corrigida pelo manager, sem dispatch de autoria.

## Workflow — perfil full

1. Leia AGENTS.md e confirme ferramentas/paths conforme o runtime; isso não exige child de preflight.
2. Input com diretório/arquivo de feature existente → selecione e releia os artefatos; não crie outra feature. Novo pedido → crie `.features/{YYYY-MM-DD}_{HHMM}-{short-desc}/`. Orquestrado → use exatamente o diretório recebido; nunca derive subpastas novas.
3. Reconcilie status, perguntas, gates, revisões e evidências conforme a reconciliação de estado; o arquivo específico vence o manifesto.
4. Crie/atualize `manifest.md` com links, estado real e ponto de retomada.
5. Faça dispatch somente quando os pré-requisitos da folha estiverem válidos. Reuse aprovação vinculada ao conteúdo atual; não despache autores dependentes antecipadamente para invalidar status ou aguardar outra folha.
6. `spec`: handshake Autor → revisão documental. Em `blocked`, persista `Clarifications Needed`, apresente ao usuário e ceda o turno; nunca responda por suposição.
7. Valid spec → apply **Solution Gate**: `Shared Contract` closed|none; UX/Arch recorded `not-applicable` or `draft` before delegation.
8. Cada solução aplicável segue autoria → revisão documental. Dispare ux e arch independentes antes de aguardar, com write sets exclusivos e Discovery Ledger D# da spec. Questões de produto/contrato retornam à spec.
9. Planeje somente com spec e soluções aplicáveis ready e revisão documental aprovada, demais soluções not-applicable e Shared Contract closed|none.
10. Delegue plan com write set plan.md e validation.md. Um autor produz tasks e roteiro na mesma passagem, consumindo o template/rubrica de validation. Faça uma revisão documental do par; blocker de produto/contrato retorna à origem.
10b. **User Scope Gate**: a autorização vive em `spec.md > Questions and Decisions` (`C#`) e o manifest espelha a referência com timestamp, ou `not-required`. Não peça novamente se o plano estiver dentro do envelope já autorizado. Expansão adicional ou `plan blocked` por Scope Budget exige evidência e confirmação sobre o resultado concreto; persista a decisão na spec via delegate e redespache o plano. A revisão documental não confirma escopo pelo usuário.
11. Confira ambos os artefatos contra o pedido e as regras descobertas, não apenas pela presença de IDs. Devolva cenário omitido à spec, ou lacuna de método/asserção ao V# de origem; não promova a prontidão com a lacuna aberta. Registre a revisão correspondente de cada artefato. Não despache outra autoria de validation após o par aprovado. Em legado com plan válido e apenas roteiro pendente, use validation para essa lacuna sem refazer plan.
12. Confira revisões e gates das fontes pertinentes; derive ready somente com aprovações válidas e zero decisão material pendente. Não releia documentos inalterados fora do alcance.
13. Pedido de planejamento encerra com o resultado. Se implementação já estiver autorizada, a sessão raiz continua com execute quando os pré-requisitos estiverem satisfeitos, sem nova confirmação ou controlador adicional.

### Revisão documental via JEV

Leia [../jev/SKILL.md](../jev/SKILL.md) e [artifact-review.md](../jev/references/artifact-review.md). Após cada autoria, o manager confere os checks diretos e agrupa a rubrica semântica em uma requisição, sem subagent documental de rotina. Inclua divergências entre fontes na mesma consulta pertinente; não adicione uma segunda consulta consultiva sobre os mesmos critérios.

Casos inconclusivos/indisponíveis seguem para reviewer independente. O manager registra a revisão, mas não corrige conteúdo da folha nem resolve decisões do usuário por probabilidade. Resume Dispatch, autorização e invalidação continuam verificados diretamente.

### Resume Dispatch — full

| Real state | Next action |
|---|---|
| Spec missing/draft/blocked/rejected | `spec` |
| Spec ready; applicable UX/Arch incomplete | `ux`/`arch` |
| Solutions ready; plan incomplete | plan com autoria conjunta de plan.md e validation.md |
| Plan ready+approved; user scope gate open | manifest `blocked`; ask the user |
| Plan ready+approved; validation missing/draft/blocked ou revisão pending/rejected/inconclusive | `validation` no primeiro blocker corrigível; decisão material retorna à origem |
| Validation running/done/fail | Reconcilie com execute; não promova autoria nem reinicie validação por suposição |
| Material question open | manifest `blocked`; ask the user |
| All ready and approved | manifest ready; execute se implementação autorizada, ou resultado do planejamento |

### Autoria → revisão documental

1. Resolva o SKILL.md desta instalação; delegue a folha com papel, paths, write set, perfil e evidência exigida. Aplique os parâmetros de delegação conforme RUNTIME; não selecione a skill apenas pelo nome.
2. Confira o artefato. Questão material → blocked na fonte selecionada, sem consulta nem criação de manifesto no compacto.
3. Sem questões materiais e com checks diretos completos → aplique artifact-review.md à rubrica da folha ou às duas rubricas do par plan/validation. Chame JEV diretamente; use reviewer independente somente no encaminhamento previsto. Não consulte duas vezes o mesmo candidato sem mudança relevante.
4. Rejeição → autor inspeciona critério/fontes; divergência pode seguir à revisão independente. Quando houver correção necessária, consolide os achados em uma rodada da fase e retorne ao autor, respeitando o orçamento comum. Decisão/evidência ausente mantém blocked.
5. Aprovado → confira a revisão e persista diretamente os campos administrativos de aprovação na folha, conforme RUNTIME. Não reinvoque o autor. Alteração substantiva retorna ao autor e reabre os critérios afetados; o manifesto apenas deriva o estado da fonte.

## Solution Gate

No perfil full, as superfícies da spec localizam o impacto; a decisão pendente determina a necessidade do documento:

- UX: fluxo/estado/interação/acessibilidade novo ou materialmente alterado que demande desenho. Ajuste localizado com solução estabelecida pode referenciar o padrão existente no plan.
- Arch: decisão material de contrato, persistência/migração, autorização/segurança, fronteira de componentes ou integração. Usar um handler/backend existente não exige, por si, um arch separado.
- Registre `not-applicable` com motivo e fonte quando a solução existente bastar. Incerteza relevante exige investigar/desenhar a solução; não use o perfil para omitir decisão necessária.
- Shared Contract deve estar `closed|none` antes de UX/Arch paralelos. Cada folha escreve seu arquivo; divergência de contrato volta à spec.
- O plan consome spec e soluções aplicáveis aprovadas. Não crie documento vazio para satisfazer uma superfície nominal.

## `manifest.md` Template

```markdown
# {Feature} Manifest

Status: draft | ready | running | done | fail | blocked
Created: {YYYY-MM-DD HH:MM}
Updated: {YYYY-MM-DD HH:MM}

Spec: ./spec.md
UX: ./ux.md
Arch: ./arch.md
Plan: ./plan.md
Validation: ./validation.md
User Instructions: ./user-instructions.md
Workflow profile: full
Execution state: ./plan.md
Authorship checkpoint: 3 (diagnóstico, sem bloqueio automático)
Authorship budget: {none | limite explícito e origem; transferir ao plan sem duplicar}

## Derived Index

| Artefato | Referência | Estado derivado / motivo de not-applicable |
|---|---|---|
| {spec/ux/arch/plan/validation} | {path} | {estado da fonte ou motivo} |

- Scope confirmed by user: {not-required | spec:C# | missing}
- Next action/source: {folha de autoria ou plan:resume}
- Blockers: {referência à fonte ou none}

## Evidence Index

- {link or command evidence}

## Latest Evidence

- {latest produced evidence or pending}
```

## Rules

- `manifest.md` is an index, not a substitute for `spec.md` or `plan.md`.
- Never assume status, resume point, blockers or evidence; confirm in docs/commands or record pending.
- Pedido de correção/implementação → complete apenas a autoria necessária e continue com execute na sessão raiz. Pedido só de planejamento termina no planejamento. Esta skill não altera produto.
- No extensive technical detail in the manifest.
- Spec returns `Clarifications Needed` → relay questions to user, re-invoke spec with answers; never `ready` with open clarifications nor answer by guessing.
- `spec.md` blocked on a product decision → leave `plan.md` missing or marked blocked.
- `plan.md` diverges from `spec.md` → stop and update the spec first.
- On completion, the manifest must point to enough evidence to validate the DoD.
- Never `ready` when the next run would have to guess contract, persistence, harness or target files.
- Aplique Solution Gate pelas decisões materiais necessárias, registrando fonte/motivo para not-applicable.
- `not-applicable` in the manifest satisfies the solution gate; `missing` after the solution step is a blocker.
- No full, a revisão cobre spec, soluções aplicáveis e o par plan/validation em uma consulta conjunta. No compacto, uma consulta de plan cobre contrato, solução local e roteiro. A aprovação documental não substitui o aceite independente da execução.
- **User Scope Gate** is mandatory on any spec expansion beyond the literal request: never dispatch `validation` or execution without `Scope confirmed by user` recorded in the manifest. A revisão documental nunca substitui confirmação do usuário.
- **Rodadas e limites**: aplique checkpoints e limites explícitos de RUNTIME, incluindo correções de todos os artefatos e do preparo. Três rodadas não exigem nova autorização. Troca de artefato/causa não zera o contador; transfira-o ao plan quando disponível.
- Aplique a invalidação por impacto de RUNTIME: requisito/decisão/método alterado reabre somente artefatos e critérios dependentes. Aprovações não afetadas permanecem válidas; alterações administrativas não exigem nova autoria.
- Input existente → confira revisão, escopo, aprovações e evidência. Reuse fontes válidas; corrija somente divergências confirmadas, sem reescrita ou nova consulta por rotina.
- Não marque done com questão, blocker, evidência pendente, revisão rejected/pending/inconclusive ou retomada indefinida nas fontes.
- Encaminhe execução e retomada pelo RUNTIME, incluindo `manager` quando o pedido for de orquestração dedicada.

## Checkpoint (mandatory)

Antes do lote/handoff, registre o delta na fonte de estado: plan no compacto; manifesto durante autoria completa até existir plan. Atualize índices em conjunto, sem nova rodada por timestamp ou leitura. Registre duração observada de autoria/revisão e rodadas da fase.

## State & Memory

- Fonte de execução é plan; autoria vive na folha pertinente. Manifest é índice derivado. Grave somente o delta necessário, sem promover status por resumo.
- Context keeps only: feature dir, current artifact/step, open blockers, next action. Everything else is a pointer (path + resume point), re-read on demand.
- Antes do handoff, persista fontes e referências de resultado; derive o índice quando existir. No compacto, não crie manifesto.
- Compacting = projecting into pointers, never inventing. A summary never upgrades status. On divergence, the file wins; re-read.
- No fechamento, não edite arquivos fora da feature.

## Context Isolation

- Delegue a autoria coordenada com owners exclusivos. No full, plan e roteiro validation compartilham o mesmo autor; não lance children separados para esse par.
- Delegue folhas e, quando necessário, reviewers independentes com os parâmetros por papel de RUNTIME e contexto mínimo. Passe o slice necessário e links para consulta; não imponha releitura de artefatos inalterados fora do escopo.
- Run applicable `ux`/`arch` in parallel when supported; otherwise serialize; pass only the spec as anchor contract plus needed docs.
- Pass minimal context: request, paths, `AGENTS.md`, feature dir and relevant docs.
- Ferramenta de delegação indisponível → siga `../../references/RUNTIME.md`, registre blocker e nunca simule revisão independente ou autoria delegada inline.

## Final Response

On completion, respond with:

- `Summary`: perfil, artefatos efetivamente necessários e estado da fonte.
- `Will be done`: planned scope in product language, no excessive detail.
- `Next action`: resultado do planejamento, execução já autorizada com execute ou decisão realmente pendente.
- `Pending`: blockers, open questions or `none`.
- `Evidence`: files read/updated and confirmed facts.
