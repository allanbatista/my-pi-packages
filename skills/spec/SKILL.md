---
name: spec
description: Cria, revisa e mantém `spec.md` e registra a instrução literal em `user-instructions.md`, dentro de `.features/{YYYY-MM-DD}_{HHMM}-{short-desc}/`. Use para especificação, contrato de produto, Definition of Done, classificação de intenção, esclarecimento de requisitos ou revisão antes do plano técnico.
---

# Feature Spec

## Runtime & Delegation

Read and follow `../../references/RUNTIME.md` for runtime, delegation, isolation, state reconciliation, and checkpoints.

Autoria usa os parâmetros por papel de RUNTIME; revisão documental segue a skill JEV. O manager pode persistir exclusivamente metadados administrativos de aprovação na revisão conferida, sem reinvocar o autor.

Use this skill to close the product contract before any technical plan. Edite somente `spec.md` e `user-instructions.md` dentro da feature; nunca manifest, plan, produto, testes, configs ou migrations.

No guesswork: investigate before concluding, cite concrete evidence, and record any claim you cannot confirm via file, command, log, test, browser, or user response as `pending`.

When invoked by another feature-workflow skill, run as a child `delegate` with contexto mínimo (fresh) (see `../../references/RUNTIME.md`), receiving only the request, project root, feature dir, and needed docs.

## Workflow

1. Leia o `AGENTS.md` do projeto.
2. Identify project root and feature folder. In real doubt: standalone asks; orchestrated records in `Clarifications Needed`. Use an existing `.features/{YYYY-MM-DD}_{HHMM}-{short-desc}/` when indicated; otherwise create one with local date/time and kebab-case ASCII `short-desc`.
3. Persist the literal user instruction in `user-instructions.md` (feature folder) with date/time before any processing; never summarize, edit, or remove earlier instructions.
4. Determine execution mode: **standalone** (user invoked the skill directly; can answer questions) or **orchestrated** (invoked by another feature-workflow skill with isolated context; cannot ask mid-run). See `Clarification Protocol`.
5. If input is a feature dir or file (`manifest.md`, `spec.md`, `plan.md`), treat as review: read existing feature files before deciding status (pending questions, contradictory decisions, weak DoD, missing contract/persistence, spec/plan/manifest divergence, missing evidence).
6. Faça discovery somente nas dimensões afetadas pelo pedido — contratos, persistência, rotas, jobs, configuração, testes, dependências e operação pertinentes — e trace o fluxo atual afetado quando existir. Não imponha varredura de todo o repositório para uma correção local. Para superfície comprovadamente nova, registre `none — greenfield` com base em `D#`; ausência de fluxo existente não é uma pendência. Record every finding in the `Discovery Ledger` with `ID` (`D#`), source, evidence, impact. Claims without evidence become `pending`. Quando `graphify-out/graph.json` existir, leia-o como evidência auxiliar; não presuma ferramenta Graphify disponível.
7. Classifique o escopo da implementação com base na descoberta. Registre cada objetivo como história de usuário ou de sistema consumidor e relacione suas regras aos R#. Para cada uso previsto no pedido, trace a entrada habitual até o resultado que o consumidor deve obter, inclusive em correções localizadas.
8. Raise material clarifications via the taxonomy (see `Clarification Protocol`), prioritized by (Impact × Uncertainty), no máximo 5 de alto impacto per round. Only a doubt that **does not change** scope, acceptance, contract, persistence, UX, security, rollout, or validation may become an explicit assumption.
9. Resolve per mode: standalone asks in batch and waits; orchestrated fills `Clarifications Needed`, sets `Status: blocked`, returns control to the manager.
10. Build traceability: every requirement in **EARS** form linked to a Discovery `D#` or a recorded decision; every acceptance criterion in **Given/When/Then** with a validation surface (see `Requirements Grammar`).
11. Apply the **Minimalism Gate** to every requirement. Explicitly ask: (a) was it literally requested in `user-instructions.md`? (b) is it fundamental to, and aligned with, the client's requested functionality/result? (c) what can be removed or simplified without impacting the request? Se (a) e (b) forem não, move it to `Out of Scope` or raise a question; if (c) identifies a safe reduction, simplify before proceeding. Always question motivation: who asked and why; record `none` when no safe removal remains.
11b. Preencha Scope Size Estimate com novas superfícies e estimativas de arquivos/linhas, comparando-as ao pedido literal. Expansão exige confirmação do usuário registrada em Questions and Decisions; revisão documental não concede essa autorização. Sem confirmação, registre Clarifications Needed e Status: blocked.
12. Explicitly close contract, persistence, mandatory evidence, and out-of-scope before `Status: ready`.
13. Write or update only `spec.md`. Do not write `plan.md`.
14. Aplique o Fail-Closed Clarification Gate. Orquestrado: grave draft/blocked e retorne ao manager, que consulta JEV e registra a revisão sem reinvocar o autor. Standalone: aplique a revisão documental abaixo. Correções seguem checkpoints e limites explícitos de RUNTIME; somente limite explícito esgotado usa ceiling e decisão/evidência ausente mantém blocked.
15. Respond per `Final Response`; orchestrated returns only the `Delegation Result` from `../../references/RUNTIME.md`.

## Revisão documental via JEV

Leia [../jev/SKILL.md](../jev/SKILL.md) e aplique [artifact-review.md](../jev/references/artifact-review.md) à rubrica abaixo. O manager consulta no modo orquestrado; standalone, esta skill faz a requisição. Não crie um guardian de rotina nem uma consulta consultiva adicional.

Envie a instrução literal, requisitos candidatos, decisões registradas e fontes D#. Julgue por requisito a aderência ao pedido, necessidade, minimalismo e aceite observável. Decisão de produto ausente continua em Clarifications Needed.

## Fail-Closed Clarification Gate

Antes da revisão documental ou de Status: ready, procure decisões materiais com A: TBD, pending ou origem explicit assumption. Registre-as em Clarifications Needed, marque blocked e retorne as perguntas. Não faça a consulta nem avance a UX/Arch/plan enquanto faltar decisão material.

## Requirements Grammar (EARS + Gherkin)

Write each requirement in EARS form (trigger + subject + response = testable):

- Ubiquitous (always active): `The system must <response>.`
- Event: `When <trigger>, the system must <response>.`
- State: `While <precondition>, the system must <response>.`
- Optional: `Where <feature present>, the system must <response>.`
- Unwanted: `If <trigger>, then the system must <response>.`
- Complex: combine trigger + state in one sentence.

Derive os cenários das histórias, regras do pedido e fontes D#/C#. Examine limites, entradas inválidas, permissões, transições, repetição, concorrência e falha/recuperação conforme o fluxo afetado. Se condições interagirem, use uma tabela de decisão com as combinações que produzam resultados distintos. Registre os critérios como `Given <estado e dados concretos>, When <ação>, Then <resultado observável e efeitos proibidos pertinentes>`. A quantidade acompanha as variações reais de comportamento. Exemplos equivalentes podem compartilhar um critério com dados parametrizados.

Fundamente o resultado esperado na regra e em exemplos verificáveis independentemente do código de produção. O cenário deve permitir escrever suas asserções com os dados informados. Registre a aplicabilidade das dimensões que afetem a cobertura e encaminhe decisão material sem fonte à clarificação.

Calibration:

- Weak requirement (vague, no trigger, untestable): "The system must handle invalid coupons correctly."
- Good requirement (EARS event): "When the user applies an expired coupon at checkout, the system must reject the coupon and show 'Coupon expired'."
- Weak acceptance: "Invalid coupons don't work."
- Good acceptance (Gherkin): "Given a cart with an expired coupon, When the user confirms checkout, Then no discount is applied And the 'Coupon expired' message appears."

## Template

```markdown
# {Feature}

Status: draft | ready | blocked | ceiling
Created: {YYYY-MM-DD HH:MM}
Updated: {YYYY-MM-DD HH:MM}
Review: pending | approved | rejected | inconclusive
Review method: jev | independent | legacy
Review evidence: {revisão/inputs, checks diretos, consulta ou veredito | none}

## Objective

{What must exist or change from the user/system point of view.}

## Context

{Why this is needed, known current state, relevant constraints.}

## Discovery Ledger

| ID | Source | Finding | Evidence | Impact | Status |
|---|---|---|---|---|---|
| D1 | {file/command/doc/user response} | {confirmed fact or gap} | {path, short excerpt, command, or decision} | {how scope/contract/validation changes} | confirmed/pending |

## Intent Classification

- User intent: {focused/localized | end-to-end feature | pending}
- Rationale: {why this classification is correct}
- Cobertura E2E: {usos previstos no pedido e respectivos fluxos-alvo}

## Actors and Flows

- Histórias e regras relacionadas: {Como <ator ou sistema>, quero <ação/capacidade>, para <resultado/objetivo>; R# e fonte D#/C#}
- Actors/systems affected: {users, systems, jobs, consumers, APIs, or none}
- Current flow: {fluxo atual ponta a ponta, base D# | none — greenfield comprovado, base D#}
- Fluxo-alvo por uso: {quem usa → entrada real → ação ou dado → resultado observável pelo consumidor}

## Scope

- {Included}

## Scope Size Estimate

- New surfaces beyond the literal request: {count + list — APIs/routes, tables/collections, jobs/consumers/queues, screens/pages, packages, workflows}
- Estimated files: {product: n, tests: n, docs/CI: n}
- Estimated lines: {product: n, tests: n}
- Vs literal request: {same magnitude | Nx expansion}
- User confirmed expansion: {yes — decision C# origin: user | no → Clarifications Needed}

## Out of Scope

- {Excluded}

## Questions and Decisions

`C#` usa uma sequência única com `Clarifications Needed`; ao resolver, mova o item sem alterar seu ID.

- [C1] Q: {question}
  A: {answer/decision} — origin: {user | recorded decision | explicit assumption}

## Requirements Traceability

| ID | Need | Requirement (EARS) | Acceptance criterion (Given/When/Then) | Validation surface | Basis | Status |
|---|---|---|---|---|---|---|
| R1 | {user/system need} | {EARS requirement} | AC1.1 — {Given/When/Then criterion} | {superfície aplicável} | {D# ou C#} | defined/pending |

## Contract and Persistence

- Changed contracts: {public/internal contracts or none}
- Persistence: {where state/config/data lives, or none}
- Validation surfaces: {frontend/backend/job/infra/browser/API/consumer/data/database/integration/CLI/documentation}
- Ambiguities: {none | pending decision}

## Shared Contract

> Minimum contract shared between `ux` and `arch` before the parallel spawn. Use `none` when only one surface runs or a point fix has no new contract.

- Status: closed | none | pending
- Payloads/fields: {fields, types, nullability, or none}
- States and errors: {HTTP codes/domain errors, messages exposed to the user, or none}
- Minimum sequence: {who calls whom, order, or none}
- Basis: {D# or decision}

## Clarifications Needed

> none = nothing blocks `ready`. no máximo 5 de alto impacto items, prioritized by (Impact × Uncertainty). Trivial doubts don't belong here: they become explicit assumptions in `Questions and Decisions` or `Out of Scope`.

- [C1] Category: {functional scope | data model | flow/UX | non-functional | integration/dependencies | edge cases/failures | contract | persistence | rollout | terminology | security | constraints/tradeoffs | completion signals/DoD}
  Question: {high-impact question}
  Blocks: {scope | contract | persistence | acceptance | rollout | validation}
  Options: {A) ... | B) ... | short answer}
  Recommended: {option + 1-sentence justification}

## Spec Readiness Gates

- [ ] `AGENTS.md` and cited sources were read.
- [ ] Every requirement is in EARS form and references a Discovery finding (`D#`) or a recorded decision.
- [ ] Histórias e regras têm critérios Given/When/Then com dados, resultados fundamentados nas fontes e superfície de validação, cobrindo as condições que alteram o comportamento.
- [ ] Every requirement passed the Minimalism Gate: literal request, fundamental and aligned with the client's requested functionality/result, removal/simplification review, and lowest complexity meeting acceptance; the rest is in `Out of Scope`.
- [ ] Scope Size Estimate preenchido; expansão confirmada pelo usuário ou registrada em Clarifications Needed. Revisão documental não fecha autorização pendente.
- [ ] `Clarifications Needed` = none, or `Status: blocked`.
- [ ] `plan.md` can be written with no pending product decision.
- [ ] `Shared Contract` = `closed` or `none` before the parallel spawn `ux`∥`arch`.

## Definition of Done

- [ ] Objetivo e requisitos cobertos por critérios de aceite observáveis.
- [ ] Discovery and traceability support scope and acceptance criteria.
- [ ] Changed public/internal contracts are listed.
- [ ] Métodos de validação e evidências esperadas definidos; pré-requisitos ausentes registrados.
- [ ] Needed automated tests are split between task focus and final phase gate.
- [ ] Required real evidence for frontend/backend/job/infra is defined.
- [ ] Revisão documental aprovada, com critérios e evidências registrados.
```

## Rubrica da revisão documental

Confira os critérios verificáveis diretamente e envie os julgamentos semânticos em uma requisição, conforme artifact-review.md. Registre cada resultado e sua fonte em `Review evidence`; probabilidades não substituem checks objetivos.

- [pass/fail] Every requirement is in EARS form (When/While/Where/If-Then/ubiquitous).
- [pass/fail] Histórias e regras do pedido estão cobertas por cenários Given/When/Then com dados concretos, resultados fundamentados nas fontes, efeitos proibidos pertinentes e superfície de validação. As condições que mudam o resultado têm exemplos, inclusive combinações relevantes e falhas. Os exemplos permitem definir asserções independentemente da implementação.
- [pass/fail] Every fact used in the spec references a Discovery finding (`D#`) with evidence.
- [pass/fail] `Intent Classification` is justified by findings, not guesswork.
- [pass/fail] Cada requisito tem pedido literal ou necessidade comprovada e complexidade proporcional. O autor identifica simplificações nas fontes; excessos são removidos ou viram questão. JEV verifica esses critérios sem produzir sugestões textuais.
- [pass/fail] Every requirement's motivation was questioned: who asked and why; a requirement with no literal request nor task essentiality is in `Out of Scope` or became a user question.
- [pass/fail] Every requirement is at the lowest complexity meeting the acceptance criterion; no obvious simplification was ignored.
- [pass/fail] Scope Size Estimate corresponde aos requisitos; expansão tem confirmação do usuário ou Clarifications Needed aberta. JEV e suposições não fecham essa decisão.
- [pass/fail] Taxonomy covered: no material question left unasked; `Clarifications Needed` consistent with state (none ⇒ no open high-impact item).
- [pass/fail] No material decision closed by assumption; every material answer references user, recorded decision, or `D#` evidence.
- [pass/fail] Contract, persistence, validation, and out-of-scope closed or `none` justified.
- [pass/fail] `Shared Contract` = `closed` or `none` when `ux` and `arch` run in parallel; fields/errors/sequence cannot stay `pending`.

Critério não atendido retorna à autoria; decisão/evidência ausente mantém `blocked`. Aplique rejeição ou revisão independente conforme artifact-review.md e registre os achados nas fontes. Somente `Review: approved` com os demais gates satisfeitos permite `Status: ready`; isso não comprova execução.

## Rules

- Keep content free of implementation details.
- Ask only after investigating what the repo, docs, and existing artifacts can answer.
- Ask everything that materially shapes scope, acceptance, contract, persistence, UX, security, rollout, or validation, batched and prioritized by taxonomy (max 5 per round). Record an assumption only when it changes none of those surfaces.
- Requisitos usam EARS e critérios de aceite usam Given/When/Then; desvios de formato são corrigidos na revisão.
- Every fact references a `D#` from the `Discovery Ledger` with evidence, or a recorded decision; otherwise `pending`.
- Persist the literal user instruction in `user-instructions.md` (feature folder) before any processing; define scope and requirements against it and question motivation.
- Do not mark requirements, scope, contracts, persistence, or validation as defined without evidence or a recorded decision.
- No `Status: ready` without `Discovery Ledger`, `Requirements Traceability`, and `Spec Readiness Gates` filled and `Clarifications Needed` = none.
- Spec `ready` significa contrato e critérios aprovados. Produto `done`, fora desta skill, exige validação prática com evidências.
- Even if the user says "fix", "implement", or "execute", create/refine `spec.md` and stop; no product patches.
- Start with the smallest scope faithful to the request; do not turn a localized fix into an end-to-end feature without evidence or an explicit decision.
- Any requirement beyond the minimum to complete the task goes to `Out of Scope`, even if useful; it returns only with an explicit user request or decision (check the literal instruction). A requirement simplifiable without losing acceptance must be simplified. Always question motivation.
- Expansão além do pedido literal é decisão material: pergunte ao usuário ou registre Clarifications Needed. A revisão documental não substitui essa confirmação.
- If real intent is ambiguous between point fix and end-to-end feature, record `pending` in `Intent Classification` and ask before `Status: ready`.
- Status: ready exige revisão documental aprovada e ausência de decisões de produto pendentes para escrever plan.md.
- No `Status: ready` if contract, persistence, validation surface or required evidence, affected user, or out-of-scope is ambiguous.
- When ambiguity blocks safe execution, ask the user (standalone) or record in `Clarifications Needed` and set `Status: blocked` (orchestrated).
- On receiving an existing file or directory, treat as review: fix/refine `spec.md` before concluding; never accept an inherited ready status unchecked.
- If `plan.md` or `manifest.md` reveals a product gap, pull it into `spec.md` as a pending question/decision.
- Se o manifesto precisar de reconciliação, retorne links/status ao manager; esta skill não edita `manifest.md`.
- Não aceite revisão genérica: registre critérios, fontes, checks diretos e resultado da consulta ou do reviewer independente.

## Clarification Protocol

Clarify without violating isolation. Detect the mode at the start (Workflow step 4).

- Standalone (user invoked the skill directly): group material clarifications into one prioritized batch (max 5), present to the user, wait for answers, record in `Questions and Decisions`, continue. Repeat in batches if a new high-impact doubt arises.
- Orchestrated (invoked by `manifest`/another skill with isolated context): never ask mid-run. Fill `Clarifications Needed` with `C#` IDs, save `spec.md`, set `Status: blocked`, and return control to the manager with the `Clarifications Needed` block copied into the final response. Do not invent answers or mark `ready`.

Taxonomy to sweep before asking (mark each Clear/Partial/Missing; Partial/Missing that changes a material surface always becomes a question): functional scope, data model, flow/UX, non-functional attributes, integration/dependencies, edge cases/failures, constraints/tradeoffs, contract, persistence, rollout, terminology, completion signals/DoD.

Resume (orchestrated), when re-invoked with answers referenced by `C#`:

1. Read `spec.md` (source of truth) and the received answers.
2. Move each resolved item from `Clarifications Needed` to `Questions and Decisions` with answer and origin; propagate impact to Scope, Requirements, Contract/Persistence, Acceptance.
3. Re-run discovery only in areas affected by the answers.
4. Se surgir nova dúvida de alto impacto, reabra Clarifications Needed e retorne; caso contrário, prossiga à revisão documental antes de ready.

## Checkpoint (mandatory)

Antes da revisão ou handoff, persista em `spec.md` somente deltas ainda não registrados de conteúdo, `Status`, `Review`, `Review evidence`, retomada e bloqueios. Atualize `Updated:` junto de uma alteração relevante, conforme RUNTIME; sem delta, preserve arquivo e data. A consulta deve receber o conteúdo atual, sem exigir uma data nova a cada revisão.

## State & Memory

- The file is the source of truth, not the context. Write the delta into `spec.md` (Discovery Ledger, decisions, status) before moving on (write-before-forget).
- Context keeps only: feature dir, current requirement/clarification, open blockers, next action. Everything else is a pointer (path) re-read on demand.
- Compacting = projecting into pointers, never inventing. A summary never upgrades status (pending→confirmed/ready). On divergence, the file wins and is re-read.
- Validation surfaces localizam o impacto. Documentos UX/Arch separados dependem de decisão material de fluxo/acessibilidade ou arquitetura/contrato/persistência/segurança/integração, conforme Solution Gate; mera presença de frontend/backend não os torna obrigatórios.
- `Shared Contract` must be closed before the manifest spawns `ux`∥`arch`; conflicts unresolved here become `pending` and block `ready`.
- Não edite `AGENTS.md` ou arquivos fora da feature.

## Context Isolation

- When a manager exists, accept orchestrated invocation as a child `delegate` with contexto mínimo (fresh).
- Do not inherit irrelevant context from the manager session.
- Pass only minimal artifacts: request, paths, `AGENTS.md`, and feature docs.
- Orquestrado: não faça a consulta/revisão nem converse com o usuário; retorne Delegation Result ao manager conforme RUNTIME.

## Final Response

On completion, respond with:

- `Summary`: classified intent, objective, and agreed scope.
- `Will be done`: expected results from the user/system point of view.
- `Clarifications Needed` (only when `Status: blocked` by clarification): copy the block with `C#` IDs, category, question, what it blocks, and the recommended option.
- `Resume` (same case): feature dir + instruction that the re-invocation must pass the answers referenced by `C#`.
- `Open items`: questions, blockers, or `none`.
- `Evidence`: files read/updated and confirmed facts supporting the spec.

Orchestrated: replace the human response with the `DELEGATION_RESULT`; the root manager presents questions to the user.
