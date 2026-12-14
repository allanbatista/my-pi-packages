---
name: execute
description: Investiga, coordena e executa mudanças, diretamente em tarefas locais elegíveis ou com workers, mantendo aceite independente. Use para implementar, corrigir ou retomar trabalho e produzir validação prática.
---

# Feature Execute

## Runtime & Delegation

Follow `../../references/RUNTIME.md` (runtime, delegation, isolation, state reconciliation, checkpoints).

Esta skill concentra investigação, coordenação e execução. Leia pedido, diff e contratos. Em correções, comprove o problema antes de intervir. Faça funcionar o menor fluxo autorizado e comprove o resultado. No compacto, o registro mínimo inline basta para começar, sem autoria ou revisão documental de rotina. Pedido só de diagnóstico termina no diagnóstico. Escolha direct ou delegated pelos critérios de RUNTIME. Em ambos, o aceite final pertence a outro agente.

### Write Boundary — fail-closed

Em delegated, o principal altera somente plan.md, o ledger V# e o manifest existente; produto, testes, configs e helpers pertencem aos workers. Em direct, também implementa e testa no write set explicitamente atribuído a main. Os ledgers não entram no write set de workers paralelos. Falha retorna ao produtor responsável; nunca corrija um arquivo enquanto outro owner o estiver editando.

No guessing: investigate before delegating or concluding; demand concrete evidence from workers/validators; record a blocker for any premise unconfirmable via file, command, log, test, browser, or user answer. "Done" = practical validation with working evidence on the affected path, not "the code looks right".

Workers e validators recebem o slice da task/lote, paths e evidências pertinentes. Modelo/esforço seguem as instruções aplicáveis conforme RUNTIME.

## Workflow

1. Leia AGENTS.md e resolva perfil, root, branch, paths e fontes de estado conforme RUNTIME. Confirme ferramentas e capture baseline; não crie canary separado.
   Prepare ou reutilize o worktree da tarefa conforme `references/RUNTIME.md` e repasse o checkout e a branch ao worker.
2. No compacto, registre diretamente no plan pedido/autorização, resultado esperado, write set/owner e método real de prova; não bloqueie a implementação por plan ready, JEV ou roteiro formal ainda incompleto. Complete esses registros/revisões após fazer funcionar, antes do aceite final. No full, resolva contratos e decisões materiais com as fontes aplicáveis antes dos efeitos dependentes. Manifest só quando coordenar documentos for necessário. Pedido só de diagnóstico/planejamento não autoriza implementar.
3. Ao retomar, confira somente owner, revisão, diff e evidência relevantes. Plan running/fail com task pendente é retomável dentro da autorização e dos limites explícitos; ceiling legado segue a verificação de origem em RUNTIME. Reabra os V# afetados antes da correção. Não duplique trabalho aplicado nem apague histórico.
4. Registre no plan modo/motivo, lote, tasks, write sets, owners, validação, orçamento e próxima ação, proporcionalmente ao trabalho. Antes de escrever, o produtor confirma root/branch, acesso, alvos e ambiente necessários ao fluxo real. Disponibilidade de validator é requisito do aceite final, sem impedir começar a implementação/coleta autorizada.
5. Main em direct e cada worker em delegated seguem a sequência do prompt do produtor abaixo. Vincule a prova de funcionamento e os testes de regressão aos dados e asserções dos V#. Em delegated, dispare workers independentes antes de aguardar, com write sets, dados, outputs, portas e operações Git disjuntos. Em retomadas delegadas, siga a [retomada em RUNTIME](../../references/RUNTIME.md#retomada-de-agentes).
6. Após a produção, confira o diff contra o write set e o resultado da autorrevisão aplicável. Registre a evidência como pending, inclusive quando main implementou. Retorno vazio de worker exige inspecionar artefatos/owner, não relançar automaticamente. Monte o lote de aceite somente com tasks concluídas e inputs estáveis.
7. Submeta esse lote a um único workflow-validator independente, read-only. O veredito deve cobrir cada task/V# explicitamente; aprovação parcial não promove os demais. O mesmo aceite pode fechar a fase quando cobrir o gate final e seu E2E.
8. Rejeição consolidada abre uma rodada corretiva da fase, incluindo ambiente e evidência. O produtor responsável (main ou worker) corrige; um validator independente confere o delta conforme a [retomada em RUNTIME](../../references/RUNTIME.md#retomada-de-agentes). Aplique checkpoints e limites explícitos de RUNTIME, sem zerar contadores ao trocar causa, owner ou modo; continue as correções autorizadas enquanto houver progresso verificável.
9. Para fechar a fase funcional, reúna o menor E2E completo após a última mudança relevante e os testes focados escritos depois da prova. Reuse prova válida conforme RUNTIME. Não execute pipeline/suíte ampla aqui: pertencem somente ao gate anterior ao PR ready em ship-pr-to-deploy. Coleta faltante cabe ao produtor; confira o lote final sem repetir prova ou aceite suficientes.
10. Tasks concluídas, todos V# aplicáveis pass, E2E/aceite final atual e nenhum blocker → plan done. No compacto, registre no Resultado final o veredito independente sobre todo o objetivo. No full, feche validation e derive os índices. Ausência de prova funcional não é divergência administrativa.
11. Grave tempo observado de preparação/implementação/testes/revisão e rodadas da fase. Se houver próxima etapa necessária e já autorizada, a sessão raiz a seleciona e continua; caso contrário, apresente resultado ou bloqueio concreto.

## Integração e aceite do objetivo

- Uma feature conclui no próprio plan. Quando houver várias, registre no plan responsável o objetivo completo, planos das partes e dependências/write sets entre elas; use os ledgers existentes, sem novo controlador ou documento de progresso.
- Partes independentes podem avançar em paralelo nos ambientes autorizados. Integre na ordem das dependências e preserve mudanças alheias; conflitos retornam ao owner.
- Após integrar, confira se a evidência atual cobre o código, ambiente e todo o objetivo. Se faltar cobertura ou houver mudança relevante, um worker executa o menor E2E integrado afetado; êxitos isolados das partes não comprovam integração.
- Envie ao workflow-validator final o pedido original, as decisões de escopo, o diff do candidato e a prova atual. Ele confere os usos e as atualizações de ambientes existentes conforme RUNTIME, inclusive os que o roteiro possa ter omitido. Se faltar cobertura, o produtor completa a prova e a validação independente confere o delta conforme a [retomada em RUNTIME](../../references/RUNTIME.md#retomada-de-agentes).
- Registre `Resultado final` no plan com revisão/inputs, referência ao E2E aplicável e veredito independente. `done` exige todas as tasks/partes concluídas, V# aplicáveis em pass, nenhum blocker e nenhum trabalho necessário pendente. A prova de mudanças em instruções segue RUNTIME.
- Falha retorna ao menor responsável e reabre somente critérios dependentes. Preserve provas anteriores, contadores e retomada; agregue rodadas únicas conforme RUNTIME.

## Validation Correction Reopen

Uma falha reabre no plan somente a task/lote responsável e, no ledger selecionado, os V# dependentes. Preserve evidência histórica como invalidada e aponte a causa/próxima ação. Índices são derivados depois; não exija regravar a mesma transição em três documentos antes de despachar.

Contrato/método aprovado e inalterado preserva a revisão documental; mudança substantiva retorna à origem e invalida o alcance identificado. A autorização existente cobre as correções necessárias dentro do escopo. Registre esse retrabalho nas rodadas da fase; somente um limite explícito aplicável pode causar ceiling, sem dispensar o aceite.

## Apoio consultivo do JEV

Após inspecionar o diff e as evidências do worker, o manager pode ler [../jev/SKILL.md](../jev/SKILL.md) quando houver dúvida semântica sobre aderência ou relato. Envie a task aprovada, trechos relevantes do diff, critérios e evidência bruta.

- Use Noul: a alteração corresponde à task? Introduz escopo não aprovado? Alguma afirmação de conclusão extrapola a prova produzida?
- Registre o sinal apenas nos documentos permitidos. Paths/write sets, execução dos testes e status continuam verificados diretamente; uma probabilidade não comprova corretude do código.
- Preserve uma conferência independente por lote/tentativa, após os workers produtores. Não crie child para JEV nem substitua o aceite por probabilidade.

## Fronteiras do principal

- Pode registrar progresso em plan e no ledger V# selecionado, derivando os índices existentes. No compacto, ambos vivem em plan.md.
- May ask the user for clarification when a decision blocks safe execution.
- Em delegated, não implemente produto nem corrija testes. Em direct, implemente somente o escopo atribuído a main; a evidência produzida continua pendente até aceite independente.
- Sem colaboração para o validator, registre o aceite final pendente e continue implementação/coleta autorizadas. Não declare done nem simule revisão independente inline.

## Delegation Prompts

Implementation worker:

```text
You are the worker responsible for this task/phase only.
Leia AGENTS.md e o slice recebido de plan/contrato/V#. Consulte apenas as fontes adicionais necessárias; spec/validation separados só existem no full.
Root/worktree: {caminho canônico}; antes de escrever, confirme root/branch e os pré-requisitos mutáveis de ambiente/ferramentas/alvos desta task.
Efeitos autorizados: {nenhum | operações aprovadas e origem da autorização}. Preserve mudanças preexistentes fora do write set; siga a política de worktree de `references/RUNTIME.md` e só faça ações destrutivas, operações em produção, commit/push/PR/merge/tag/deploy ou envio de mensagens com a autorização aplicável.
Limite de trabalho/checkpoint: {task delimitada}; não amplie o escopo. Redija segredos nas evidências.
Scope: {task/fase}
Parallel batch: {batch-id | sequential}
Files/responsibility: {write set}
DoD: {DoD}
Required practical evidence: {required evidence}
Allowed automated tests: only tests focused on this task's changes, unless the plan explicitly requires more.
Antes de corrigir um problema, reproduza a falha pela entrada afetada ou confira evidência direta da ocorrência. Registre condições, esperado, observado e referência à prova do estado anterior. Se a falha continuar sem comprovação, prossiga apenas com o diagnóstico desse problema e indique o que falta.
Implemente a solução correta mais simples para o escopo autorizado. Prove o uso solicitado desde a entrada real até o resultado para o consumidor, cobrindo em correções o cenário que falhava. Se a prova de funcionamento falhar, corrija e repita. Só após essa prova crie ou atualize e execute testes focados de regressão. Testes existentes podem apoiar o diagnóstico. Use os V# para escrever asserções que detectem os defeitos previstos. Ao criar ou reutilizar E2E, confira o propósito previsto no V# e se os dados, a ação e as asserções executam o AC# de aceitação associado, quando houver. Em correções reproduzíveis, versione ou reutilize o E2E da entrada afetada. Execute o mesmo teste em ambiente isolado na base e no candidato. Retorne revisões, comando, falha pela causa esperada e aprovação na revisão corrigida. Se alguma execução estiver impedida, registre a comparação como bloqueada e indique a causa. Nova alteração de comportamento exige nova prova antes de ajustar testes. Pipeline completo, act e suíte ampla pertencem ao gate anterior ao PR ready. Para instruções, aplique a distinção entre edição documental e comportamento do agente de RUNTIME.
Em mudanças de código ou testes, após a prova e as regressões focadas, faça a autorrevisão de [legibilidade e manutenção](../../references/RUNTIME.md#legibilidade-e-manutenção) antes de devolver o lote. Simplifique o que for comprovadamente dispensável no escopo autorizado. Se editar, repita a prova do fluxo afetado e as regressões no resultado final. Inclua o resultado da autorrevisão no retorno, sem conceder aceite.
Return `DELEGATION_RESULT` with a structured delta: files_changed, commands_run (exit code), evidence_produced, follow_ups/blockers.
If a recipe repeats (>=2-3 times), flag it as a project-skill candidate in follow_ups.
```

Validation worker:

```text
Você é o validator independente deste lote/fase; não implementou seus itens.
Parâmetros de modelo/esforço: instruções aplicáveis conforme RUNTIME.
Leia os critérios/tasks/V# do lote, as fontes necessárias e os resultados dos workers. No compacto, contrato e validação estão no plan.
Não edite arquivos, implemente correções, execute testes ou comandos de mutação. Inspeção read-only de arquivos, diffs e evidências persistidas é permitida.
Check the executable/observable evidence already produced: browser, API, consumer, logs, manual smoke, commands with outputs, artifacts.
Confira cada task/V# do lote e a validade dos inputs da evidência, seja o produtor main ou worker. Conceda pass individualmente. No lote final, parta do pedido original, das decisões de escopo e do diff. Para cada uso, confira consumidor, entrada habitual e resultado na mesma execução do candidato. Use o diff para identificar atualizações de ambientes existentes e aplique o critério de aceite de RUNTIME. Indique jornada omitida e teste que ainda passaria com o efeito errado. Devolva a lacuna ao artefato ou produtor responsável antes do aceite, mesmo com suíte verde.
Para código ou testes, aplique de forma independente os critérios de [legibilidade e manutenção](../../references/RUNTIME.md#legibilidade-e-manutenção) ao diff integrado, inclusive entre tarefas. Registre o resultado no parecer. Devolva falhas ao produtor e mantenha pendente o que não puder conferir.
Reject code-reading-only, generic evidence, or tests without proof of the affected behavior.
Verify alignment with requirements, DoD, expected files, validation items, practical evidence, and obvious regressions.
Return only `DELEGATION_RESULT` with approved/rejected, evidence checked, and minimal fix.
```

## Rules

- Implementação por main em direct ou worker em delegated; aceite por validator independente, sem participação na implementação dos itens.
- Parâmetros e política de reutilização seguem RUNTIME.
- Verificação de ambiente pertence ao produtor; confirmação proporcional na retomada. Limites ficam na message/plano, nunca em parâmetros inexistentes da API.
- O validator é distinto do produtor; quando houver worker, são children diferentes com contexto mínimo e sem histórico da sessão.
- Parallel batches: spawn first, wait after; never serialize independent tasks.
- O produtor prioriza fazer funcionar e depois executa testes focados; pipeline/suíte ampla somente no gate anterior ao PR ready.
- Validators never run automated tests; they check practical evidence and block weak delivery.
- Reject generic reports; require changed files, executed commands, results, verifiable working evidence.
- O principal registra, coordena e decide a próxima etapa; em nenhum modo aprova sozinho a implementação.
- No parallelism for tasks sharing files, state, migration, contract, or validation sequence.
- Never mark `done` with a blocker, open question, missing or `pending` evidence, failing test, or missing independent validation.
- On resume: start at manifest/plan resume point; revalidate state before delegating.

## Skill Extraction

Repeatable tasks become project skills, not re-executed boilerplate.

- Trigger: same recipe (step/command/validation sequence) ≥ 2–3 times within or across features (workers flag candidates in `follow_ups`); record in `plan.md`.
- Ação: registre somente o candidato em `follow_ups`. Criar uma skill de projeto exige task explicitamente aprovada no plano, write set exclusivo e worker → validator.
- Runs **only** on the main worktree, **after** merge, **one extraction at a time** — never parallel with sub-feature worktrees or another extraction. Exclusive write set: `{project}/skills/{skill-name}/`.
- Guardrail (skill YAGNI): one-offs never become skills; extract only with real repetition and a stable procedure.

## Checkpoint (mandatory)

Antes do lote/handoff, registre o delta na fonte plan.md e no ledger V# quando necessário. Um checkpoint cobre todos os dispatches independentes do lote; não duplique estado em índices nem repita leitura por timestamp.

## State & Memory

- Plan é a fonte de execução e aceite integrado; resultados V# ficam no ledger selecionado. Manifest, quando existir, é índice derivado. Retomada de loop.md legado segue RUNTIME; registre só deltas relevantes.
- Manager context holds only: feature dir, current batch/task, open blockers, next action. Worker/validator transcripts become file deltas {files, commands, evidence} and leave context.
- Before yielding or compacting: ensure real resume point and evidence; collapse long ledgers to last 10 + rollup. Compacting projects into pointers, never invents; summaries never upgrade status; on divergence the file wins.

## Context Isolation

- Pass to each delegation only: task/phase, paths, write set, DoD, required evidence, `arch.md`/`ux.md` slice, feature docs.
- Never pass full conversations, prior reasoning, or context unreferenced in the docs.
- Subagent needing extra context → record the missing artifact and send only that artifact.

## Final Response

On completion, respond with:

- `Executed`: completed tasks/phases, parallel batches run, workers used, files changed, approved evidence.
- `Failed`: rejected tasks/phases, cause, evidence, next fix.
- `Pending`: blockers, open decisions, missing validations, or `none`.
- `How to validate`: commands/checks the user can run and expected result.
- `Final summary`: feature status, resume point, next action.

Em trabalho maior, persista o resultado e continue a próxima etapa autorizada; não encerre apenas pela troca de skill.
