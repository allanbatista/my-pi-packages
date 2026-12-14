---
name: arch
description: Cria ou revisa arch.md para decisões estruturais de contrato, persistência, segurança ou integração. Use para desenho ou revisão de arquitetura.
---

# Feature Architecture

Resolve decisões materiais de arquitetura antes do plano técnico.

## Runtime & Delegation

- Follow `../../references/RUNTIME.md` (runtime, delegation, isolation, state reconciliation, checkpoints).
- Autoria usa os parâmetros por papel de RUNTIME; revisão documental segue a skill JEV. O manager pode persistir exclusivamente metadados administrativos de aprovação na revisão conferida, sem reinvocar o autor.
- Edite somente `arch.md`; never product code, tests, configs, migrations or files outside the feature dir.
- No guessing: investigate first, cite concrete evidence; any premise unconfirmed by file/command/log/test/browser/user answer goes to `pending`/blocker.
- Invoked by another workflow skill → run as child `delegate`, contexto mínimo (fresh) (see `../../references/RUNTIME.md`), receiving only request, project root, feature dir and needed docs.

## Applicability

- Crie arch.md separado quando houver decisão material de contrato, persistência/migração, autorização/segurança, fronteira de componentes ou integração. Uso de backend existente não basta; solução estabelecida pode ser referenciada no plan. Pedido explícito de arquitetura mantém sua aplicabilidade.
- Otherwise don't create it: answer `arch not applicable` with the evidence (spec surfaces) and return control.
- Runs in parallel with `$my-feature-workflow:ux`; both use the same spec as anchor contract.

## Workflow

1. Read project `AGENTS.md`.
2. Mode: **standalone** (direct user invocation) or **orchestrated** (child do manager — sem perguntas no meio da autoria). See `Clarification Protocol`.
3. Confirme `spec.md` em `ready` com revisão documental aprovada. Caso contrário, não crie nem promova `arch.md`; se já existir, marque `blocked` e retorne o motivo ao manager.
4. Confirme aplicabilidade pelas decisões estruturais do Solution Gate; ausência de decisão material usa not-applicable com fonte/motivo, sem omitir risco pendente.
5. Existing `arch.md` input → treat as review: read before deciding status.
6. **Technical Discovery**: start from the spec `Discovery Ledger` (`D#` fornecidos pelo manager); trace components, data model, contracts, integrations, jobs/consumers, telemetry. Record spec-uncovered architecture findings in the `Architecture Ledger` (`A#`, source, evidence). If the spec ledger is insufficient for design decisions, run full discovery and escalate via `Open Questions`. Quando `graphify-out/graph.json` existir, leia-o como evidência auxiliar; não presuma ferramenta Graphify disponível.
7. Define **approach** vs alternatives (ADR-lite) with rationale and tradeoffs, aligned to the spec `Shared Contract`.
8. Close: component boundaries, data model/schema, contract design (endpoints/payloads/versioning), interaction sequence, failure modes, migration and rollback, non-functionals (perf/security/scale). For every decision, component, data element and contract, apply a minimalism check: is it necessary for an approved spec requirement, aligned with the client's requested functionality/result, and removable or simplifiable without impact? Remove or simplify excess; escalate a product gap to `spec` instead of deciding it here.
   - Preencha `Component Boundaries` para os módulos afetados. Use as convenções do `AGENTS.md`, da arquitetura versionada e dos módulos análogos para definir a localização. Reaproveite módulos com a responsabilidade adequada. Justifique pelo requisito aprovado a criação de módulos ou divergências da convenção.
9. Traceability: link every architectural decision to a spec EARS requirement and um `D#`, `A#` ou decisão registrada na spec.
10. Product doubt → orchestrated: `Open Questions` + `Status: blocked`; standalone: ask.
11. Write or update only `arch.md`.
12. Orquestrado: grave draft/blocked e retorne; o manager faz a consulta JEV e registra a revisão sem reinvocar o autor. Standalone: aplique a revisão documental abaixo. Aplique checkpoints e limites explícitos de RUNTIME; decisão/evidência ausente mantém blocked.
13. Respond per `Final Response`; orchestrated returns only the `Delegation Result` from `../../references/RUNTIME.md`.

## Revisão documental via JEV

Leia [../jev/SKILL.md](../jev/SKILL.md) e aplique [artifact-review.md](../jev/references/artifact-review.md) à rubrica abaixo. O manager consulta no modo orquestrado; standalone, esta skill faz a requisição. Não crie um guardian de rotina nem uma consulta consultiva adicional.

Envie requisitos aprovados, restrições, Shared Contract, proposta/alternativas e fontes A#. Julgue cobertura, necessidade dos componentes e compatibilidade dos contratos. Viabilidade, segurança e performance exigem evidência técnica; JEV não as comprova por probabilidade.

## Template

```markdown
# {Feature} — Architecture

Status: draft | ready | blocked | ceiling
Spec: ./spec.md
Created: {YYYY-MM-DD HH:MM}
Updated: {YYYY-MM-DD HH:MM}
Review: pending | approved | rejected | inconclusive
Review method: jev | independent | legacy
Review evidence: {revisão/inputs, checks diretos, consulta ou veredito | none}

## Applicability

- Backend affected: {yes | no} — evidence: {spec surfaces}

## Architecture Ledger

| ID | Source | Finding | Evidence | Impact | Status |
|---|---|---|---|---|---|
| A1 | {component/schema/contract/integration/doc} | {fact or technical gap} | {path, excerpt, command, log} | {how design changes} | confirmed/pending |

## Approach (ADR-lite)

- Chosen: {approach}
- Alternatives: {A) ... | B) ...}
- Rationale: {why chosen}
- Tradeoffs: {accepted cost}

## Component Boundaries

| Pacote ou módulo (caminho relativo) | Localização dos arquivos | Responsabilidade e limites | Interfaces e dependências permitidas | Fonte da regra |
|---|---|---|---|---|
| {módulo afetado ou proposto} | {caminhos relativos ou padrões esperados por tipo de arquivo} | {responsabilidade coesa e operações que pertencem ao módulo} | {interfaces expostas e direção dos imports entre módulos} | {caminho da regra ou exemplo no repo, ou decisão justificada} |

## Data Model

- {entities, schema changes, indexes, invariants, or none}

## Contract Design

- {endpoints/events, payloads, versioning, compatibility, or none}

## Interaction / Sequence

- {interaction sequence across components for the target flow}

## Failure Modes & Rollback

- Failure modes: {what can fail and the effect}
- Migration: {order, backfill, or none}
- Rollback: {rollback de aplicação/config e recuperação de dados persistidos, com compatibilidade | none justificado}; `git revert` não desfaz dados gravados.

## Non-Functional

- {perf, security, scale, relevant limits or none}

## Architecture Traceability

| Requirement (EARS back) | Architectural decision | Affected contract/data | Validation | Basis | Status |
|---|---|---|---|---|---|
| {spec req} | {decision} | {contract/schema} | {command/probe/log/test} | {A# or decision} | defined/pending |

## Architecture Decisions

- [Q1] Question: {pergunta}
  Answer: {resposta}
  Basis: {D# | A# | decisão da spec | resposta do usuário}

## Open Questions

- {none | Q# com owner arch/spec, pergunta e decisão bloqueada}

## Resume Point

- Next action: {revisão documental | answer Q# | revise arch.md | none}
- Blockers: {none | blocker}

## Readiness Gates

- [ ] `AGENTS.md` and `spec.md` read.
- [ ] Approach chosen with alternatives and tradeoffs.
- [ ] Data model and contract design closed or `none` justified.
- [ ] Minimalism and client alignment reviewed; unnecessary architecture was removed or simplified.
- [ ] Migration and rollback defined when state/contract changes.
- [ ] Every backend requirement has a traceable architectural decision (`D#`, `A#` ou decisão registrada).
- [ ] Revisão documental aprovada, com critérios e evidências registrados.

## Definition of Done

- [ ] Architecture sustains every backend requirement with traceability.
- [ ] Contract and persistence designed, not merely cited.
- [ ] Migration/rollback and failure modes defined.
- [ ] Revisão documental aprovada, com critérios e evidências registrados.
```

## Rubrica da revisão documental

Confira os critérios verificáveis diretamente e envie os julgamentos semânticos em uma requisição, conforme artifact-review.md. Registre cada resultado e sua fonte em `Review evidence`; probabilidades não substituem checks objetivos.

- [pass/fail] Every spec backend requirement has a supporting architectural decision.
- [pass/fail] Cada decisão, componente, dado e contrato é necessário para requisito aprovado e alinhado ao pedido. O autor identifica simplificações e remove excessos; JEV julga necessidade/alinhamento sem produzir sugestões textuais.
- [pass/fail] Cada fronteira criada ou alterada define caminhos conferíveis, responsabilidade coesa e dependências permitidas, com fonte versionada ou decisão justificada.
- [pass/fail] Chosen approach has explicit alternatives and tradeoffs.
- [pass/fail] Data model supports requirements; contract designed (not just "changes: yes").
- [pass/fail] Migration and rollback defined when state/contract changes.
- [pass/fail] Cada decisão referencia D#, A# ou decisão registrada.
- [pass/fail] Relevant failure modes and non-functionals covered or `none` justified.

Critério não atendido retorna à autoria; decisão/evidência ausente mantém `blocked`. Aplique rejeição ou revisão independente conforme artifact-review.md e registre os achados nas fontes. Somente `Review: approved` com os demais gates satisfeitos permite `Status: ready`; isso não comprova execução.

## Rules

- Technical design and decisions only; no task decomposition (that's `plan`).
- Don't decide product: a missing product decision becomes a blocker pulled to `spec.md`.
- Actually design contract and data model; "contract changes: yes/no" is not enough.
- Abordagem sem alternativas/tradeoffs explícitos deve ser corrigida na revisão.
- Migration and rollback mandatory when schema/contract/flag touched.
- Every decision references requisito EARS e base `D#`, `A#` ou decisão registrada; sem base, fica `pending`.
- Even if the user says "implement", this skill creates/refines `arch.md` and stops.
- Existing `arch.md` → review; never inherit a ready status unchecked.
- Runs in parallel with `ux` without seeing `ux.md`; conflict with `Shared Contract` or a UX premise becomes `Open Questions` (orchestrated: `Status: blocked`); final reconciliation in `plan`.
- Alteração arquitetural após aprovação rebaixa `Status: draft` e `Review: pending`.
- Não aceite revisão genérica: registre critérios, fontes, checks diretos e resultado da consulta ou do reviewer independente.

## Clarification Protocol

- Standalone: agrupe perguntas e mova as resolvidas para `Architecture Decisions`. Questão de produto/contrato retorna à spec; não a feche apenas na arquitetura.
- Orchestrated: never ask mid-way; fill `Open Questions` with `Q#` IDs, set `Status: blocked`, save `arch.md`, return to the manager with the block copied in the final response.

## Checkpoint (mandatory)

Antes da revisão ou handoff, persista em `arch.md` somente deltas ainda não registrados de conteúdo, `Status`, `Review`, `Review evidence`, `Open Questions` e `Resume Point`. Atualize `Updated:` junto de uma alteração relevante, conforme RUNTIME; sem delta, preserve arquivo e data.

## State & Memory

- Source of truth is the file, not context; write the delta to `arch.md` before proceeding (write-before-forget).
- Context holds only: feature dir, current decision/contract, open blockers, next action. The rest is a pointer, re-read on demand.
- Compacting = projecting to pointers, never inventing. A summary never upgrades status; on divergence, the file wins.

## Context Isolation

- With a manager, accept orchestrated invocation as child `delegate` with contexto mínimo (fresh).
- Don't inherit irrelevant manager-session context.
- Pass only minimal artifacts: request, paths, `AGENTS.md`, `spec.md`, feature docs.
- Orquestrado: sem consulta/revisão nesta folha e sem conversa com o usuário; retorne Delegation Result conforme RUNTIME.

## Final Response

On completion respond with:

- `Summary`: applicability, chosen approach, status.
- `Will do`: boundaries, data, contract, sequence designed.
- `Planned validation`: commands/probes/logs per decision.
- `Open Questions` (only when `Status: blocked`): copy the block with `Q#` IDs.
- `Resume` (same case): feature dir + instruction to re-invoke with `Q#` answers.
- `Pending`: blockers, technical questions or `none`.
- `Evidence`: files read and facts supporting `arch.md`.

Orchestrated: replace the human response with the `DELEGATION_RESULT`.
