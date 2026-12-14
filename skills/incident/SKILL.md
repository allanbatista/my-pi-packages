---
name: incident
description: "Manager de incidente e causa raiz na sessão raiz: descobre erros de produção, investiga, planeja e delega correção, acompanha deploy e monitora o pós-deploy. Use para incidente, degradação, pico de erros ou pedido de investigação, correção, deploy e monitoramento."
---

# Incidente em Produção

Manager de operação na **sessão raiz** que generaliza o fluxo de incidente em produção, orquestrando (por `read`) as skills do workflow do pacote: `../plan/SKILL.md`, `../validation/SKILL.md`, `../execute/SKILL.md` e `../ship-pr-to-deploy/SKILL.md`. Correções seguem execute, com produtor definido pelo modo direct/delegated e aceite por workflow-validator independente. Direct só atende correções locais elegíveis; operações produtivas/destrutivas permanecem fora desse modo e exigem sua autorização própria.

Paths `../<skill>/SKILL.md` são relativos ao diretório desta skill, nunca ao cwd do produto.

Persista `Authorized scope: investigate | fix | ship | rollback` conforme o pedido. Investigação é read-only; corrigir não autoriza deploy, e ler ship não amplia escopo. Prepare resultado/diagnóstico concreto antes de solicitar autorização ainda ausente.

## Runtime & Delegation

Leia `../../references/RUNTIME.md` para o contrato de delegação, isolamento, reconciliação de estado e checkpoints.

O manager recebe o incidente e garante sua resolução com evidência: identifica serviço/ambiente, descobre erros, investiga a causa raiz, planeja a correção enxuta, implementa, publica e monitora até o gate "tudo corrigido" (ou causa externa comprovada, ceiling, blocker ou rollback). Selecione diretamente a próxima skill pelo estado do incidente, conforme RUNTIME; não há controlador intermediário. Execute cobre integração e aceite final, mantendo diagnóstico e monitoramento neste incidente. Managers ficam na raiz; children (`delegate`/`worker`/`workflow-validator`/`reviewer`) recebem contexto mínimo. Skills reutilizadas são lidas pelo path, sem emitir invocações textuais entre skills.

Sem ferramentas de colaboração obrigatórias, persista `blocked`; não simule child ou aprovação. Papéis são contratos na message, não perfis selecionáveis da API. Confirme ferramentas e paths; grave checkpoint antes de delegar, declare write set e exija read-only de reviewers documentais/validators, conferindo o diff após o retorno.

Modelo/esforço seguem as instruções aplicáveis conforme RUNTIME.

## Entrada e identificação do alvo (a)

1. Leia o relato e confirme o root canônico do alvo com inspeção read-only (`git -C <root> rev-parse --show-toplevel`). Resolva artefatos contra esse root, nunca contra cwd incidental. Toda message informa o worktree absoluto e exige workdir correspondente em comandos/leitura/escrita. Registrar o incidente em `.features/{YYYY-MM-DD}_{HHMM}-{short-desc}/incident.md` (ou reusar o fluxo de feature do pacote — spec/plan/validation — quando o repo-alvo usar).
2. Identifique o **serviço/ambiente-alvo**: repo (o do usuário), `AGENTS.md` do projeto-alvo (instruções e convenções locais — **vencem**), worktree/branch, grupo/stream CloudWatch e ambiente (prod/staging). Instruções do repo-alvo têm precedência sobre os defaults desta skill.
3. **Alvo ambíguo** (repo, serviço, componente ou ambiente incerto) → registre as perguntas no `incident.md`, copie ao usuário e retorne `blocked` **sem despachar subagents**. Não invente o alvo.

## Descoberta/CloudWatch (b) — subagent investigador

Após identificar o alvo, delegue investigação com parâmetros do runtime, janela, paths, write set e evidência exigida. Da coleta à confirmação da causa, encaminhe a investigação conforme a [retomada em RUNTIME](../../references/RUNTIME.md#retomada-de-agentes).

- **Janela configurável**: default últimas 24h; em pico, 1h antes do primeiro erro.
- **Comandos aws cli concretos** (CloudWatch genérico; fallback documentado abaixo):
  - Erros por grupo/stream: `aws logs filter-log-events --log-group-name <grupo> --filter-pattern ERROR --start-time <ms> --end-time <ms>`
  - Consulta agregada (Logs Insights): `aws logs start-query --log-group-name <grupo> --start-time <epoch-segundos> --end-time <epoch-segundos> --query-string "fields @message | filter @message like /ERROR/ | stats count(*) by @message"` → `aws logs get-query-results --query-id <id>` até status terminal; Scheduled/Running ainda não são resultado final. Insights usa epoch em segundos, enquanto filter-log-events usa milissegundos ([AWS CLI](https://docs.aws.amazon.com/cli/latest/reference/logs/start-query.html)).
  - Métricas: `aws cloudwatch get-metric-statistics --namespace <ns> --metric-name <metric> --start-time <ts> --end-time <ts> --period 300 --statistics Sum`
  - Alarmes: `aws cloudwatch describe-alarms --state-value ALARM`
- **Agrupar por mensagem/frequência/impacto** e **classificar** cada erro: regressão (mudança recente de código/versão), configuração (env var/secret/feature flag/IaC), infraestrutura (recurso esgotado, rede, dependência externa), dependência (serviço upstream/terceiro).
- **Persistir a evidência** em arquivo do incidente, ex.: `.features/{incident}/evidence/cloudwatch-*.log`, com evidência necessária e sanitizada, timestamps/IDs e resumo. Não grave tokens, credenciais, headers ou payloads com dados pessoais; mantenha material sensível fora do Git.
- **Fallback documentado para outro observability**: quando o repo-alvo indicar outro stack (Datadog, New Relic, Grafana/Loki, Sentry, etc.) ou instrução local, siga a instrução do repo e registre a fonte no `incident.md`. Instruções do repo-alvo vencem.
- Sem evidência coletada (acesso ausente, comando sem output) → `blocked` com a falha exata; não prossiga por suposição.

## Investigação de causa raiz (c)

Encaminhe ao investigador o cruzamento de **logs ↔ código ↔ testes ↔ histórico de deploys**:

- Do grupo de erros classificado, correlacione com o código correspondente (read), os testes existentes e o histórico de deploys (`git log`, tags, PRs recentes, mudanças de config) para confirmar o que mudou.
- Registre no `incident.md`: **hipótese** de causa raiz + **confirmação** com evidência (qual trecho de código, qual deploy/PR, qual config mudou e por que isso explica os erros por mensagem/frequência).
- Causa raiz não confirmável → `blocked` com a investigação pendente; nunca propale correção por chute.

## Apoio consultivo do JEV

Quando a triagem ou investigação deixar dúvida semântica, o manager/investigador com ferramentas compatíveis lê [../jev/SKILL.md](../jev/SKILL.md), antes de planejar a correção. Envie trechos sanitizados dos logs, janela/ambiente, mudanças relevantes e hipóteses.

- Use Choice para classificar famílias de erro entre `regression`, `configuration`, `infrastructure`, `dependency` e `unclear`; contagens e correlação de IDs continuam calculadas nas fontes.
- Use Noul por hipótese: há observação que a contradiz? A conclusão afirma mais que logs/código/histórico demonstram?
- Registre o sinal no incidente e investigue as discrepâncias. Classificação não confirma causalidade, não autoriza mudança produtiva ou rollback e não substitui reprodução, monitoramento pós-deploy ou aceite independente.

## Correção: plano enxuto + validation.md (d)

Antes de qualquer correção implementada:

1. **Formulação ANTES de implementar** — obrigatória: o que validar/testar antes de declarar "tudo corrigido".
2. Resolva o perfil pelo runtime. Causa conhecida e correção localizada usa registro mínimo compacto em execute e prioriza fazer funcionar/provar; complete roteiro e revisão aplicável depois da prova, antes do aceite final. Não exija JEV, plan ready ou validator disponível para iniciar essa correção autorizada. Alteração estrutural resolve decisões materiais antes dos efeitos dependentes, com fontes full aplicáveis; manifest é opcional.
3. Preserve E2E afetado e aceite independente. Reuse ambiente/método do projeto, incluindo preparo e revisões no orçamento da fase; não crie uma infraestrutura de validação paralela por padrão.

Reuso por leitura dos `SKILL.md` — nunca emita invocações textuais entre skills. Não duplique as receitas de plan/validation: orquestre-as.

## Implementação via execute (e)

Reuse `execute` lendo `../execute/SKILL.md` com `read` (aplica inline):

- Manager registra execução no plan e V# no ledger selecionado pelo perfil; incident.md mantém diagnóstico/monitoramento operacional, sem duplicar estado das tasks. O produtor implementa/coleta; um validator independente confere o lote com pass explícito por item.
- Correções seguem os modos de execute; o produtor nunca concede o próprio aceite. Toda aceitação exige workflow-validator independente.
- Falha/evidência pendente → nova tentativa (ceiling/anti-thrash) — nunca marcar `done` com item pendente/fail.

## Deploy via ship-pr-to-deploy (f)

Aplique esta seção somente quando `Authorized scope` incluir ship. Caso contrário, pare antes de commit/push/PR, registre o resultado autorizado já obtido e o próximo passo; a investigação/correção pode encerrar sem entrega quando esse for o escopo pedido.

Reuse `ship-pr-to-deploy` lendo `../ship-pr-to-deploy/SKILL.md` com `read` (aplica inline) no repo da mudança:

- fazer funcionar/provar → testes focados → commit/PR draft → CR via `reviewer` independente → fix/resolver threads → pipeline completo somente no gate de ready → ready/checks obrigatórios → squash merge do head revisado/aprovado, capturando merge_sha → tag → deploy → GitHub Release.
- Alcançar estado terminal com evidência: `DEPLOY COMPLETED`, `DEPLOY NOT APPLICABLE` ou `BLOCKED`. Nunca declarar deploy sem evidência.

## Monitoramento pós-deploy e gate "tudo corrigido" (g)

Após deploy autorizado, um worker coleta janela pós-deploy sanitizada e um validator a confere. Compare a assinatura exata antes/depois, volume e taxa de erros, com tráfego representativo ou smoke correlacionado por request/run/entity ID. Janela sem tráfego é prova insuficiente.

Gate “tudo corrigido”: E2E atual aprovado, V# aplicáveis em pass e recuperação observada sob tráfego, com aceite independente. Causa externa comprovada com degradação ativa mantém blocked com owner/handoff; não significa incidente resolvido.

Rollback exige alvo SHA/versão, impacto, procedimento versionado e autorização explícita. Use revert PR/pipeline do projeto, sem mutação manual de produção ou tags. Repita E2E e monitoramento antes de encerrar; não execute rollback automático por falha de iteração.

## Encerramento (h)

**Final Response** com evidências: o que estava errado (mensagens/classificação), causa raiz (com hipótese+confirmação), a correção aplicada (plano, itens do validation aprovados) e as evidências pré/pós-deploy (contagens, tendências, gate aprovado).

## Regras

- O principal coordena; implementação direta só pela elegibilidade de execute. O aceite sempre pertence ao workflow-validator independente.
- Evidência obrigatória — nunca "parece certo": exija arquivos alterados, comandos executados com exit code, resultados observáveis.
- Tudo corrigido exige monitoramento pós-deploy aprovado e V# aplicáveis pass no ledger do perfil, conforme gate (g).
- Reuso por leitura dos `SKILL.md` (sem invocações textuais entre skills) e sem duplicação das receitas de plan/validation/execute/ship.
- Primeiro worker confirma root/branch e pré-requisitos mutáveis antes de efeitos; sem ferramentas necessárias, blocked. Sem canary/dispatch administrativo adicional.
- Aplique modelo/esforço conforme as instruções do usuário e do projeto-alvo, seguindo RUNTIME.
- Instruções do repo-alvo têm precedência sobre os defaults desta skill (CloudWatch/observability, janelas, rollback, deploy).
- Min config work; menor sobrecarga (doc do incidente + evidência).

## `incident.md` (template/doc do incidente)

`incident.md` em `.features/{YYYY-MM-DD}_{HHMM}-{short-desc}/`:

```markdown
# {Incidente} — Incidente em Produção

Sintoma: {relato do usuário, serviço/ambiente-alvo, janela}
Erros classificados (com evidência CloudWatch):
- {mensagem} | {frequência} | {impacto} | {classificação} | {evidência: .features/{...}/evidence/cloudwatch-*.log}
Causa raiz: {hipótese + confirmação com evidência}
Correção planejada: {perfil, plan e ledger V# selecionado; compacto usa o próprio plan}
Updated: {timestamp}
Authorized scope: investigate | fix | ship | rollback
Status: running | monitoring | resolved | blocked | ceiling
Resume point: {próxima ação}
Blockers: {none | lista}
Delivery: {head_sha, reviewed_sha, green_sha, merge_sha, tag, deploy}
Mitigation/rollback: {not-applicable | planned | deployed | validated}
Monitoramento pós-deploy: {antes/depois, gate "tudo corrigido"}
```

Ou reuse o fluxo de feature do pacote (spec/plan/validation) quando o repo-alvo usar. Menor sobrecarga.

## Término / stop conditions

- **Resolvido**: gate "tudo corrigido" (g) aprovado + encerramento (h) com evidências.
- **Blocked**: decisão de produto/externo ou alvo ambíguo bloqueando avanço seguro; registre o blocker exato, pergunte ao usuário.
- **Ceiling**: antes de abrir nova rodada, confira limites explícitos de tempo, custo ou tentativas e suas origens conforme RUNTIME. Somente um limite explícito aplicável esgotado impede continuar; três rodadas são checkpoint de diagnóstico. A última rodada permitida pode concluir. Preserve contadores e reporte diagnóstico/próximo passo; sem progresso, investigue e mude a abordagem dentro do escopo.
- **Rollback**: só com autorização explícita e procedimento/evidências definidos; a operação não comprova recuperação.

## Final Response

Conclua com:

- `Sintoma`: o que o usuário relatou e o serviço/ambiente-alvo.
- `Erros classificados`: mensagens, frequência, impacto e classificação com evidência CloudWatch.
- `Causa raiz`: hipótese + confirmação com evidência.
- `Correção`: plano, itens do `validation.md` aprovados e deploy.
- `Monitoramento pós-deploy`: antes/depois e veredicto do gate "tudo corrigido".
- `Evidências`: arquivos/logs pré/pós-deploy e comandos/exit codes.
