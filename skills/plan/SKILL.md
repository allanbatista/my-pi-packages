---
name: plan
description: Cria plano compacto ou elabora plan.md e validation.md juntos no perfil full. Use para planejar tarefas e testes; implementação pertence a `execute`.
---

# Feature Plan

## Runtime & Delegation

Read and follow `../../references/RUNTIME.md` for runtime, delegation, isolation, state reconciliation and checkpoints.

Autoria usa os parâmetros por papel de RUNTIME; revisão documental segue a skill JEV.

Escopo: plan.md no compacto; plan.md e o roteiro de validation.md no full, conforme o write set autorizado. Em autoria compacta standalone, também user-instructions.md. Nunca implemente produto, testes executáveis, configs ou migrations.

No guessing: investigate before concluding, cite concrete evidence, register as blocker any premise unconfirmable via file, command, log, test, browser or user answer.

Invoked by another feature-workflow skill? Run as child `delegate`, contexto mínimo (fresh) (see `../../references/RUNTIME.md`), receiving only request, project root, feature dir and needed docs.

## Perfil compacto

Resolva o perfil conforme RUNTIME antes dos pré-requisitos completos. Para `compact`, leia `../../references/COMPACT_PLAN.md`, confira elegibilidade e escreva o plano curto com contrato, tasks, ambiente, V#, orçamento e retomada. Spec/UX/Arch/validation separados não são pré-requisitos.

Em pedido de implementação compacta, execute pode iniciar com o registro mínimo inline de RUNTIME, sem despachar esta autoria nem exigir revisão documental prévia. A primeira fase é fazer funcionar; complete o plano/revisão aplicável após a prova e antes do aceite final. Pedido explícito de planejamento segue a autoria abaixo.

Ao gravar o plano ou preparar execução autorizada em Git, siga a política de worktree em `references/RUNTIME.md`.

Orquestrado: retorne draft e a versão produzida; o manager aplica a revisão documental de COMPACT_PLAN e registra o resultado sem chamar novamente o autor. Standalone: faça a consulta e persista o resultado conforme artifact-review.md. Correção substantiva volta à autoria; o workflow-validator aprova os resultados da execução. Pedido só de planejamento encerra aqui; implementação já autorizada continua com execute pela sessão raiz.

As seções restantes descrevem o perfil `full`.

## Autoria conjunta no perfil full

Um único autor escreve plan.md e validation.md na mesma passagem. Leia [../validation/SKILL.md](../validation/SKILL.md) somente como referência para Formulação do Checklist, Template e Rubrica; isso não despacha outro autor nem executa testes. Spec e soluções aplicáveis devem estar aprovadas, mas o plan candidato não precisa de aprovação antes de escrever seu roteiro.

O plano guarda tasks/dependências/owners/orçamento; validation.md guarda método, resultados esperados e progresso V#. Relacione cada task e R#/AC# aos V# pertinentes sem duplicar o roteiro no plano. Preserve evidências, resultados e contadores existentes; alterações reabrem apenas dependentes. Use os V# existentes como matriz de cobertura: compare o pedido e suas regras ao que cada teste realmente demonstra, não apenas ao nome do teste ou ao resultado da suíte.

A revisão usa uma requisição para o par, com ambas as rubricas e critérios identificados por artefato, conforme artifact-review.md. Registre o resultado correspondente em cada documento; execução só começa com os dois aptos. Se o usuário limitar a escrita a plan.md, respeite e informe o roteiro pendente. Em retomada com um documento já aprovado, altere/revise somente o alcance necessário, sem exigir nova coautoria por rotina.

## Workflow

1. Read project `AGENTS.md`.
2. Determine mode: **standalone** (direct invocation) or **orchestrated** (child do manager). If input is a feature dir or file, read existing artifacts before deciding status.
3. Locate the feature `spec.md`. If missing, register blocker and return to manager; do not emit `$my-feature-workflow:spec`. Read `ux.md` and `arch.md` when present (solution sources: usability/architecture); reconcile contract conflicts, register blocker if unresolvable.
4. Review existing state: open questions, contradictory decisions, weak DoD, missing contract/persistence/validation handoff, spec/plan/manifest divergence, missing evidence.
5. If `spec.md` is `draft` or `blocked`, do not invent product decisions; record the block.
6. Preflight before planning implementation: AGENTS, Graphify when present, worktree, affected contracts, existing/new files, available validation commands.
7. Produce `Impact Map` before phases/tasks: affected surfaces, evidence, files/owners, need for change, validation, risk. Backend tasks derive from `arch.md` decisions; frontend tasks from `ux.md`. The plan reconciles both parallel solutions.
8. Each task/phase derives from one or more `Impact Map` rows.
9. Build a DAG of phases/tasks: dependencies, write sets, shared validations, sync points.
10. Group parallel batches when tasks/phases are independent, have disjoint write sets and own validation.
11. If contract, persistence, validation handoff, Impact Map or target files are ambiguous, register blocker in `plan.md` with `Escalation: spec | ux | arch | manifest` and return to manager — this skill never edits `spec.md`/`ux.md`/`arch.md`; never create an executable plan by guessing.
12. Crie/atualize plan.md e o roteiro de validation.md na autoria conjunta acima. Não execute testes nesta skill.
13. Orquestrado: retorne os dois artefatos draft/blocked, identificando a revisão de cada um; o manager consulta JEV para o par e persiste os resultados. Standalone: aplique a mesma revisão conjunta. Não reinvoque o autor só para registrar aprovação.
14. Após plan e roteiro validation ficarem ready com revisão aprovada, encerre o planejamento. A sessão raiz segue para execute somente se a implementação estiver autorizada; não despache outra autoria de validation para o mesmo roteiro.
15. Rejeição exige ajuste mínimo, incluindo autoria e preparo. Aplique checkpoints e limites explícitos de RUNTIME; três rodadas não exigem nova autorização.
16. Durante execução, `execute` atualiza status e evidência antes/depois de cada task.
17. Orchestrated: return only the `Delegation Result` (see `../../references/RUNTIME.md`); else respond per `Final Response`.

## Revisão documental via JEV

Leia [../jev/SKILL.md](../jev/SKILL.md) e aplique [artifact-review.md](../jev/references/artifact-review.md) à rubrica abaixo. O manager consulta no modo orquestrado; standalone, esta skill faz a requisição. Não crie um guardian de rotina nem uma consulta consultiva adicional.

Envie o pedido original, regras/fontes, requisitos aprovados, soluções aplicáveis, Shared Contract, Impact Map, tarefas e matriz V#. Julgue cobertura dos cenários, suficiência das asserções e consistência entre as soluções. Confira DAG, paths, write sets, contagens, orçamento e autorização diretamente.

## Template

```markdown
# {Feature} Execution Plan

Workflow profile: full
Status: draft | ready | blocked | running | done | fail | ceiling
Spec: ./spec.md
Updated: {YYYY-MM-DD HH:MM}

## Execution Rules

- Update status before and after each task.
- Never mark `done` without practical working evidence.
- Record real files when they diverge from planned.
- Record blockers with cause, impact and next action.
- Do not start implementation if contract, persistence, validation handoff or target files require guessing.
- Em correções, planeje a comprovação da falha no estado anterior como pré-requisito da alteração. Após implementar, prove o funcionamento no menor fluxo real aplicável e só então crie ou atualize e execute os testes de regressão. O roteiro pode ser planejado antes, e testes existentes podem apoiar o diagnóstico. A aplicabilidade da prova segue RUNTIME.
- Testes focados pertencem ao produtor após a prova prática; pipeline completo/suíte ampla (como act) somente no gate anterior ao PR ready, nunca por task, commit, push ou draft.

## Readiness Gates

- [ ] `AGENTS.md` read.
- [ ] Solution consumed: applicable `ux.md`/`arch.md` read and reconciled (or `not-applicable`).
- [ ] Graphify checked and used when configured.
- [ ] Dirty worktree recorded, with rule not to overwrite parallel changes.
- [ ] Public/internal contracts and persistence defined or marked `none`.
- [ ] Existing/new target files verified.
- [ ] Impact Map complete, with evidence per surface.
- [ ] Size Estimate por fase preenchido e consistente com Impact Map; Scope Budget Gate atendido ou blocked com a decisão de escopo pendente indicada à sessão raiz.
- [ ] Validation.md contém o roteiro V# produzido junto com este plano, com métodos, resultados esperados e pré-requisitos aplicáveis.
- [ ] Revisão documental aprovada, com critérios e evidências registrados.

## Impact Map

| Surface / R# / AC# | Evidence | Why it matters | Files/Owners | Change? | Validation | Risk/Notes |
|---|---|---|---|---|---|---|
| {backend/frontend/job/infra/API/browser/etc.} | {file, command, log, test, browser or decision} | {impact on requirement} | {paths/owners} | {yes/no/pending} | {concrete check} | {risk or blocker} |

## Size Estimate

| Phase | Product files/lines | Tests files/lines | Preparation helpers/files/lines | New surfaces | Vs literal request |
|---|---|---|---|---|---|
| {Phase N} | {n/n} | {n/n} | {n/n/n; reutilização existente} | {APIs/tables/jobs/screens/packages/workflows} | {same magnitude / expansion} |
| **Total** | {n/n} | {n/n} | {n/n/n} | {count} | {verdict} |

Preparação declara método existente, resultado esperado, custo/limite e write set. Sandbox/cópia de dependências/wrappers novos precisam de risco concreto e do menor mecanismo suficiente; não são requisitos padrão. Inclua esse trabalho na fase, sem orçamento paralelo oculto.

## Phase Budget and Timing

- Correction checkpoint per phase: 3 (diagnóstico, sem bloqueio automático)
- Correction budget per phase: {none | limite explícito e origem}
- Corrections used: {inclui autoria, ambiente, código e revisão; preservar ao retomar}
- Antes da primeira execução, incorpore as rodadas de autoria já registradas pelo manifest; não zere o contador ao criar este plano.

| Etapa/fase | Início | Fim | Duração observada | Rodada / causa / próximo passo |
|---|---|---|---|---|
| {planejamento/preparação/implementação/testes/revisão} | {timestamp} | {timestamp/pending} | {duração/pending} | {none ou rodada consolidada} |

Use RUNTIME para contagem, medição e ceiling. Registre só dados observados, sem executar outro agent ou teste para produzir telemetria.

Scope Budget Gate: compare produto, testes e preparo com a autorização registrada. Mais de 2.000 linhas executáveis estimadas, 8 arquivos executáveis novos ou 3 superfícies novas exige revisar tamanho/decomposição e necessidade do preparo. Tamanho isolado não exige nova autorização quando o escopo já está coberto; expansão real não autorizada mantém blocked e retorna à sessão raiz para decisão do usuário, sem exigir manifest.

## Phase 0: Preflight

Status: pending | running | done | fail
Owner/Subagent: main
Dependencies: none
DoD:
- [ ] Execution can start without guessing decisions.
Required Evidence:
- `AGENTS.md` read, Graphify/worktree verified, Impact Map complete, target files verified, validation commands defined → pointer to `./validation.md` (single source of truth for the harness/evidence).
Produced Evidence:
- {pending}
Blockers:
- {none}

## Phase 1: {Name}

Status: pending | running | done | fail
Owner/Subagent: {main | subagent-name | unassigned}
Dependencies: {none | phase/task}
Parallel Group: {sequential | batch-id}
DoD:
- [ ] {Verifiable phase outcome}
Required Evidence:
- Pointer to `./validation.md` (single source of truth for the harness/required evidence; DAG/write sets/DoD remain in this plan).
Produced Evidence:
- {pending}
Blockers:
- {none}

### Task 1.1: {Name}

Requirements: {R# / AC#}

Status: pending | running | done | fail
Owner/Subagent: {main | subagent-name | unassigned}
Parallel Group: {sequential | batch-id}
Planned Files:
- {path}
Write Set:
- {paths/patterns owned by this task}
Actual Files:
- {pending}
DoD:
- [ ] {Verifiable task outcome}
Required Evidence:
- Pointer to `./validation.md` (single source of truth for the harness/required evidence; DAG/write sets/DoD remain in this plan).
Produced Evidence:
- {pending}
Blockers:
- {none}

## Parallelism

- Batch 1: {independent tasks/phases that can start together}
- Batch 2: {tasks/phases released after Batch 1}
- Must stay sequential: {tasks/phases with dependency, shared write set or blocking validation}
- Synchronization points: {where to wait for validation before the next batch}

## Integração e resultado final

Quando houver múltiplas features, registre aqui objetivo completo, planos das partes, dependências e orçamento agregado por rodadas únicas. Antes de done, execute registra revisão/inputs, prova integrada aplicável e veredito independente cobrindo todo o objetivo. Uma feature isolada usa o mesmo aceite sem criar outro ledger.

## Validation Harness

O roteiro e as evidências vivem em ./validation.md, produzido na mesma autoria. Este plano mantém DAG, write sets, DoD e Impact Map e referencia os V# pertinentes; não duplica comandos/progresso de validação.

## Execution Ledger

- {timestamp} | Command: {cmd} | Result: {pass/fail/blocker} | Next action: {action}

## Document Review

Review: pending | approved | rejected | inconclusive
Review method: jev | independent | legacy
Review evidence: {revisão/inputs, checks, consulta ou veredito}
Evidence:
- {critério: pass|fail — prova inspecionada}
Questions:
- {none | questions blocking execution}
Critiques:
- {none | critiques blocking execution}
Required Changes:
- {none | mandatory adjustments}

## Resume Point

- Last completed task: {none}
- Next task: {task}
- Current blockers: {none}
```

## Rubrica da revisão documental

Confira os critérios verificáveis diretamente e envie os julgamentos semânticos em uma requisição, conforme artifact-review.md. Registre cada resultado e sua fonte em `Review evidence`; probabilidades não substituem checks objetivos.

- [pass/fail] Cada R#/AC# do pedido tem linha no Impact Map e task/fase correspondente. Toda task referencia seus R#/AC#.
- [pass/fail] O mapa cobre as superfícies de uso definidas na spec. Uma etapa fora desses fluxos admite `not-applicable` com fonte e motivo. Uma entrada exigida sem acesso ou prova continua no plano com a pendência registrada.
- [pass/fail] Frontend tasks derive from `ux.md`; backend tasks from `arch.md` (or spec when solution N/A).
- [pass/fail] `ux`↔`arch`↔`Shared Contract` conflicts resolved in the plan or escalated with explicit `Escalation`.
- [pass/fail] Write sets, DAG, batches and sync points are explicit and safe.
- [pass/fail] As tasks de correção preveem prova do problema antes da alteração. Cada mudança preserva a prova de funcionamento antes da escrita e execução dos testes de regressão, além do CI e do E2E final aplicáveis.
- [pass/fail] Estimativa inclui produto, testes e preparo; método e custo são proporcionais. Escopo expandido sem autorização bloqueia; orçamento de correções inclui toda a fase.
- [pass/fail] O par plan/validation mapeia requisitos, tasks e superfícies para V# com método e resultado final observável, cobrindo também a rubrica documental de validation. Roteiro ausente impede liberar execução.

Critério não atendido retorna à autoria; decisão/evidência ausente mantém `blocked`. Aplique rejeição ou revisão independente conforme artifact-review.md e registre os achados nas fontes. Somente `Review: approved` com os demais gates satisfeitos permite `Status: ready`; isso não comprova execução.

## Rules

- Allowed statuses: `draft`, `ready`, `blocked`, `running`, `done`, `fail`, `ceiling`.
- Never plan files/commands/harness/dependencies/parallelism by assumption; confirm in repo or register blocker.
- Never mark `plan.md` executable without a complete `Impact Map` and a complete `Size Estimate`.
- Scope Budget Gate distingue tamanho de expansão real; autorização existente cobre seu envelope. A revisão documental não autoriza expansão nem preparo fora do escopo.
- Every task/phase must reference a mapped surface; surface without evidence becomes blocker/pending.
- Prefer parallelizable plans when safe: split tasks by disjoint write set, independent contract and own validation.
- Do not serialize independent tasks for convenience; record an explicit parallel batch.
- Do not parallelize tasks sharing files, migrations, state, contract, critical fixtures or sequential validation.
- Mesmo em pedidos de implementação, a entrega desta skill é o plano. A sessão raiz encaminha execução e retomada pelo RUNTIME, incluindo `manager` quando o pedido for de orquestração dedicada.
- Every phase/task needs own DoD, owner/subagent, planned/actual files, required/produced evidence and blockers.
- Every feature needs `Phase 0: Preflight` and `Readiness Gates`.
- No full, o mesmo autor produz plan.md e validation.md; roteiro/progresso V# permanecem somente em validation.md. Autoria conjunta não autoriza testes nem resultado pass antecipado.
- A referenced test that does not exist yet must appear as a planned new file.
- Não acrescente nova autoria/revisão de validation se o par já estiver aprovado e inalterado. No full, roteiro ausente ou revisão pending/rejected/inconclusive impede liberar o plano como ready. No compacto autorizado, o registro mínimo permite começar a fazer funcionar conforme RUNTIME, sem antecipar o aceite final.
- Não planeje pipeline completo/suíte ampla por task ou fechamento de fase funcional; pertencem somente ao gate anterior ao PR ready. Planeje primeiro implementação/prova real e depois testes focados de regressão.
- Done requires practical working evidence, not code review or diff reading.
- Parallelize only independent tasks; record dependencies, write sets and sync points.
- For long-running work, keep checkpoints, evidence and resume point.
- On receiving an existing file/dir, treat as review: fix/refine `plan.md` before concluding; never accept inherited ready status unchecked.
- Decisão de produto pendente registra blocker e Escalation: spec (ou ux/arch) em plan.md; a sessão raiz encaminha à menor origem, usando manifest somente se a coordenação for necessária. Esta skill não edita spec/ux/arch/manifest.
- Não marque done com fase/task bloqueada, evidência pendente, DoD sem comprovação ou revisão documental não aprovada.
- Não edite `manifest.md`; retorne status, blockers e resume point ao manager.
- Não aceite revisão genérica: registre critérios, fontes, checks diretos e resultado da consulta ou do reviewer independente.

## Skill Extraction

Repetitive work becomes a project skill, not boilerplate copied into the plan.

- Trigger: the same recipe (sequence of steps/commands/validation) appears in ≥ 2–3 tasks/phases of the plan, or in previous features. Record the candidate as a note in `plan.md`.
- Ação: registre somente o candidato. Task de extração exige autorização específica, write set exclusivo e worker → validator.
- Extraction runs **only** in the main worktree (base branch), **after** merging parallel features, **one at a time** — never parallel to another extraction or sub-feature worktrees. Exclusive write set: `{project}/skills/{skill-name}/`.
- Guardrail (skill YAGNI): one-off does not become a skill. Plan extraction only with real repetition and a stable procedure.

## Checkpoint (mandatory)

Antes do lote/revisão/handoff, registre o delta relevante em plan.md, incluindo tempo observado e orçamento da fase. Leituras e atualizações administrativas não invalidam aprovações.

## State & Memory

- File is the source of truth, not context. Write the delta to `plan.md` (status, evidence, execution ledger, resume point) before proceeding (write-before-forget).
- Context holds only: feature dir, current phase/task, open blockers, next action. Everything else is a pointer (path + resume point) re-read on demand.
- Before handing off/compacting: ensure real resume point/evidence in file; collapse `Execution Ledger` to last 10 + per-phase rollup; discard subagent transcripts (keep only {files, commands, evidence}).
- Compact = project into pointers, never invent. A summary never upgrades status (pending→done). On divergence, the file wins; re-read.

## Context Isolation

- With a manager, accept orchestrated invocation as child `delegate`, contexto mínimo (fresh) (see Runtime & Delegation).
- Do not inherit irrelevant manager-session context.
- Pass only minimal artifacts: request, paths, `AGENTS.md`, `spec.md`, applicable `ux.md`/`arch.md`, feature docs.
- Modo orquestrado: sem consulta/revisão nesta folha e sem conversa com o usuário; retorne Delegation Result ao manager.

## Final Response

Reply with:

- `Summary`: technical goal of the plan and status.
- `Will do`: main phases/tasks, parallel batches and sync order.
- `Mapped impact`: affected surfaces and main evidence.
- `Planned validation`: roteiro efetivamente produzido em validation.md, cobertura e pendências; não declare testes executados.
- `Open items`: blockers, open decisions or `none`.
- `Evidence`: files read/updated and confirmed facts supporting the plan.

Orchestrated mode: replace the human answer with the `DELEGATION_RESULT`.
