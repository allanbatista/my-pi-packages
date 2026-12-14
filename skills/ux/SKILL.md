---
name: ux
description: Cria ou revisa ux.md para decisões materiais de fluxo, estados, interação e acessibilidade. Use para desenhar ou revisar usabilidade.
---

# Feature UX

## Runtime & Delegation

- Follow `../../references/RUNTIME.md` for runtime, delegation, isolation, state reconciliation and checkpoints.
- Autoria usa os parâmetros por papel de RUNTIME; revisão documental segue a skill JEV. O manager pode persistir exclusivamente metadados administrativos de aprovação na revisão conferida, sem reinvocar o autor.
- Resolva decisões materiais de usabilidade antes do plano técnico. Estética, tokens e pixels ficam para a implementação autorizada conforme ferramentas disponíveis.
- Edite somente `ux.md`. Never product code, tests, configs, migrations or files outside the feature dir.
- No guessing: investigate first, cite concrete evidence; mark `pending` any claim unconfirmed by file, command, log, test, browser or user answer.
- Invoked by another feature-workflow skill → run as child `delegate` with contexto mínimo (fresh) (see `../../references/RUNTIME.md`), receiving only request, project root, feature dir and needed docs.

## Applicability

- Crie ux.md separado quando houver decisão material de fluxo, estados, interação ou acessibilidade a desenhar. Ajuste com solução estabelecida referencia o padrão no plan; justifique not-applicable. Pedido explícito de UX mantém sua aplicabilidade.
- Sem decisão de UX aplicável → não crie o arquivo. Retorne not-applicable com fonte/motivo; lacuna material não pode ser ocultada por esse status.
- Runs in parallel with `$my-feature-workflow:arch`; both anchor on the same spec contract.

## Workflow

1. Read the project `AGENTS.md`.
2. Determine mode: **standalone** (user invoked directly) or **orchestrated** (child do manager — sem perguntas no meio da autoria). See `Clarification Protocol`.
3. Confirme `spec.md` em `ready` com revisão documental aprovada. Caso contrário, não crie nem promova `ux.md`; se já existir, marque `blocked` e retorne o motivo ao manager.
4. Confirme aplicabilidade pelo Solution Gate e pelas decisões de UX necessárias. Sem decisão material, registre a referência ao padrão existente no retorno ao plan e use not-applicable.
5. Input is an existing `ux.md` → treat as review: read before deciding status.
6. **Usability Discovery**: start from the spec `Discovery Ledger` (`D#` fornecidos pelo manager). Trace usage flows, screens/routes, reusable components, states and a11y baseline. Log UX findings not covered by the spec in the `Usability Ledger` as `U#` with source and evidence. Spec ledger insufficient for the design decision → full discovery, escalate with `Open Questions`. Quando `graphify-out/graph.json` existir, leia-o como evidência auxiliar; não presuma ferramenta Graphify disponível.
7. For each spec frontend requirement (EARS form), design usability aligned to the spec `Shared Contract`: efficient task flow, states (empty/loading/error/success), error prevention and recovery, feedback and state visibility, consistency, cognitive load, accessibility.
8. Build traceability: cada decisão ligada a requisito EARS e base `D#`, `U#` ou decisão registrada.
9. Close states, a11y and out of scope before `Status: ready`. Product doubt → orchestrated: `Open Questions` + `Status: blocked`; standalone: ask.
10. Write or update only `ux.md`.
11. Orquestrado: grave draft/blocked e retorne; o manager faz a consulta JEV e registra a revisão sem reinvocar o autor. Standalone: aplique a revisão documental abaixo. Aplique checkpoints e limites explícitos de RUNTIME; decisão/evidência ausente mantém blocked.
12. Respond per `Final Response`; orchestrated: return only the `Delegation Result` from `../../references/RUNTIME.md`.

## Revisão documental via JEV

Leia [../jev/SKILL.md](../jev/SKILL.md) e aplique [artifact-review.md](../jev/references/artifact-review.md) à rubrica abaixo. O manager consulta no modo orquestrado; standalone, esta skill faz a requisição. Não crie um guardian de rotina nem uma consulta consultiva adicional.

Envie requisitos, Shared Contract, fluxos, estados e fontes U#. Julgue conclusão das tarefas, feedback, recuperação e compatibilidade do desenho. A consulta textual não comprova pixels, acessibilidade ou funcionamento; a validação visual continua no navegador.

## Template

```markdown
# {Feature} — UX

Status: draft | ready | blocked | ceiling
Spec: ./spec.md
Created: {YYYY-MM-DD HH:MM}
Updated: {YYYY-MM-DD HH:MM}
Review: pending | approved | rejected | inconclusive
Review method: jev | independent | legacy
Review evidence: {revisão/inputs, checks diretos, consulta ou veredito | none}

## Applicability

- Frontend affected: {yes | no} — evidence: {spec surfaces}

## Usability Ledger

| ID | Source | Finding | Evidence | Impact | Status |
|---|---|---|---|---|---|
| U1 | {screen/route/component/flow/doc/response} | {usability fact or gap} | {path, excerpt, screenshot, command} | {how flow/state changes} | confirmed/pending |

## Affected Screens & Flows

- Screens/routes: {list}
- Target task flow: {efficient step-by-step for the user to complete}

## Component & State Inventory

- Components: {reused/new}
- Estados por tela: classifique empty/loading/error/success como definidos ou `not-applicable` com motivo; inclua estados de domínio aplicáveis, como denied/partial/offline.

## Usability Traceability

| Requirement (EARS front) | Usability decision | Covered states | Accessibility | Validation | Basis | Status |
|---|---|---|---|---|---|---|
| {spec requirement} | {flow/interaction/feedback} | {empty/loading/error/success} | {concrete a11y} | {browser/step/probe} | {D# / U# / decisão registrada} | defined/pending |

## Error Prevention & Recovery

- Prevention: {how the design avoids the error}
- Recovery: {how the user recovers}

## Accessibility

- {keyboard navigation, focus, contrast, labels, roles — concrete per screen}

## Out of Scope

- Estética/tokens/pixels: implementação autorizada, conforme ferramentas e instruções do projeto.
- {other exclusions}

## UX Decisions

- [Q1] Question: {pergunta}
  Answer: {resposta}
  Basis: {D# | U# | decisão da spec | resposta do usuário}

## Open Questions

- {none | Q# com owner ux/spec, pergunta e fluxo/estado/contrato bloqueado}

## Readiness Gates

- [ ] `AGENTS.md` and `spec.md` read.
- [ ] Cada requisito frontend tem fluxo, estados e a11y ligados a `D#`, `U#` ou decisão registrada.
- [ ] `Open Questions` = none.
- [ ] Error prevention and recovery covered.
- [ ] Estados empty/loading/error/success definidos ou justificados como `not-applicable` por tela; demais estados aplicáveis definidos.
- [ ] Revisão documental aprovada, com critérios e evidências registrados.

## Definition of Done

- [ ] Usability of every frontend requirement closed with traceability.
- [ ] States and accessibility defined with evidence or decision.
- [ ] Practical validation (browser/steps) defined for each flow.
- [ ] Revisão documental aprovada, com critérios e evidências registrados.
```

## Rubrica da revisão documental

Confira os critérios verificáveis diretamente e envie os julgamentos semânticos em uma requisição, conforme artifact-review.md. Registre cada resultado e sua fonte em `Review evidence`; probabilidades não substituem checks objetivos.

- [pass/fail] Each spec frontend requirement has an efficient task flow defined.
- [pass/fail] Estados por tela definidos ou `not-applicable` com evidência, incluindo estados de domínio pertinentes.
- [pass/fail] Erros preveníveis têm prevenção, falhas recuperáveis têm recuperação e falhas terminais têm feedback visível e próxima ação.
- [pass/fail] Concrete accessibility per screen (keyboard, focus, contrast, labels).
- [pass/fail] Each usability decision referencia um `D#`, `U#` ou decisão registrada.
- [pass/fail] Scope doesn't invade aesthetics/tokens (out of scope respected).

Critério não atendido retorna à autoria; decisão/evidência ausente mantém `blocked`. Aplique rejeição ou revisão independente conforme artifact-review.md e registre os achados nas fontes. Somente `Review: approved` com os demais gates satisfeitos permite `Status: ready`; isso não comprova execução.

## Rules

- Usabilidade somente; estética, tokens e pixels ficam para implementação autorizada.
- Não decida produto: reporte ao manager/usuário a correção necessária em `spec.md`; esta skill não edita a spec.
- Every usability decision referencia requisito EARS e base `D#`, `U#` ou decisão; sem base, fica `pending`.
- Classifique estados por tela como definidos ou `not-applicable` com motivo; estado aplicável sem definição bloqueia.
- Defina prevenção para erros aplicáveis, recuperação para falhas recuperáveis e feedback/próxima ação para falhas terminais.
- Concrete accessibility per screen; reject generic "follow best practices".
- Even if the user says "implement", this skill creates/refines `ux.md` and stops.
- Existing `ux.md` input → treat as review; never accept an inherited ready status unchecked.
- Runs in parallel with `arch` without seeing `arch.md`; conflict with `Shared Contract` or technical premise → `Open Questions` (orchestrated: `Status: blocked`) — final reconciliation in `plan`.
- Não aceite revisão genérica: registre critérios, fontes, checks diretos e resultado da consulta ou do reviewer independente.

## Clarification Protocol

- Standalone: agrupe até cinco perguntas materiais e mova as resolvidas para `UX Decisions`. Dúvida de produto/contrato retorna à spec e não é fechada somente em UX.
- Orchestrated: never ask mid-run. Fill `Open Questions` with `Q#` IDs, set `Status: blocked`, save `ux.md` and return to the manager with the block copied in the final response.

## Checkpoint (mandatory)

Antes da revisão ou handoff, persista em `ux.md` somente deltas ainda não registrados de conteúdo, `Status`, `Review`, `Review evidence`, `Open Questions` e bloqueios. Atualize `Updated:` junto de uma alteração relevante, conforme RUNTIME; sem delta, preserve arquivo e data.

## State & Memory

- Source of truth is the file, not context. Write the delta to `ux.md` before moving on (write-before-forget).
- Context holds only: feature dir, current requirement/screen, open blockers, next action. Everything else is a pointer, re-read on demand.
- Compacting = projecting to pointers, never inventing. A summary never upgrades status. On divergence, the file wins.
- Não edite `AGENTS.md`, skills ou arquivos fora da feature.

## Context Isolation

- With a manager, accept orchestrated invocation as child `delegate` with contexto mínimo (fresh).
- Don't inherit irrelevant manager-session context.
- Pass only minimal artifacts: request, paths, `AGENTS.md`, `spec.md` and feature docs.
- Orquestrado: sem consulta/revisão nesta folha e sem conversa com o usuário; retorne Delegation Result conforme RUNTIME.

## Final Response

On completion, answer with:

- `Summary`: applicability and `ux.md` status.
- `Will be done`: flows and states designed from a usability viewpoint.
- `Planned validation`: browser/steps per flow.
- `Open Questions` (only when `Status: blocked`): copy the block with `Q#` IDs.
- `Resume` (same case): feature dir + instruction to re-invoke with `Q#` answers.
- `Pending`: blockers, usability questions or `none`.
- `Evidence`: files/screens read and facts supporting `ux.md`.

Orchestrated: replace the human-facing response with the `DELEGATION_RESULT`.
