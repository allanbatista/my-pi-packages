---
name: validation
description: Planeja, executa ou audita validações com aceite independente por lote. Usa V# no plan compacto ou validation.md no completo. Use para roteiro, testes/E2E ou auditoria; correção de produto pertence a execute.
---

# Feature Validation

## Runtime & Delegation

Leia e siga `../../references/RUNTIME.md` para delegação, isolamento, reconciliação de estado e checkpoints.

### Ledger selecionado

Perfil compact → seções de validação/progresso do plan.md; full → validation.md. Não crie ledger duplicado. No compacto, o roteiro integra plan; no full, o autor de plan produz os dois arquivos juntos usando o template/rubrica desta skill. Não despache outra autoria/revisão para roteiro já aprovado. As menções abaixo a validation.md significam o ledger selecionado, exceto o template completo.

Em uso standalone sem plan, o escopo explícito pode ter roteiro próprio em validation.md, sem exigir uma feature completa. Aprovação/evidência existentes são reutilizadas somente pelos critérios de RUNTIME. Modelo/esforço seguem as instruções aplicáveis conforme RUNTIME.

### Modos de Operação

1. **Modo Orquestrado (child do manager):**
   - Use para uma lacuna ou alteração isolada do roteiro. No full novo, a autoria pertence a plan, que lê esta skill como referência sem despachá-la. Para revisão isolada, consuma o contrato/plano atual e identifique dependências afetadas; não refaça autoria válida.
   - Escopo: formulação exclusiva do artefato de planejamento `validation.md` da feature (nunca edita código de produto nem roda validações inline).
   - Retorna apenas o envelope canônico `DELEGATION_RESULT` para o manager.

2. **Modo standalone:** classifique a intenção como `author-review`, `evidence-audit` ou `execute` antes de delegar.
   - `author-review`: monte/revise o checklist em `validation.md` e faça somente sua revisão documental via JEV; não execute testes nem corrija produto.
   - `evidence-audit`: delegue somente a conferência read-only de evidências existentes ao validator.
   - `execute`: pedido de teste ou implementação já autorizada inclui a coleta da prova funcional. Reuse prova válida ou encaminhe os V# sem cobertura a um worker e submeta a evidência ao validator. A sessão raiz prossegue com essa coleta sem pedir autorização novamente.
   - Sem autorização de execução e com intenção ambígua, assuma planejamento. Falha que exigir mudança de produto retorna a `execute`; a autorização já existente pode cobrir a correção, mas um pedido só de teste/revisão não a concede.
   - Efeitos destrutivos e produção exigem autorização específica, sem perguntar novamente por ações já autorizadas.

### Fronteira de Escrita e Segurança (Fail-Closed)

- **Manager de Validação:** edita apenas o roteiro/progresso no ledger selecionado; no compacto, não altera contrato/tasks do plan. Estado de execução pertence ao plan, quando existir; standalone sem plan usa este ledger. Jamais edita produto, testes ou configurações.
- **Worker:** executa somente métodos e coleta de evidência autorizados, com write set explícito; não corrige produto nesta skill.
- **Validador:** contrato read-only declarado em `message`; não edita nem executa testes/mutações. Confira o diff após o retorno; o runtime não impõe permissões por papel.
- Sem adivinhação: toda conclusão deve ser sustentada por evidência concreta (stdout/stderr observável sem segredos, exit code, log, response de API, DOM/screenshot de frontend). Sem evidência reproduzível = blocker.

---

## Preflight e ambiente

Confirme ferramentas, autorização e o Execution Context: ambiente/URL, conta/entidade de teste, entrada, resultado esperado, correlação e efeitos. Pré-requisito ausente bloqueia execução dependente, não a autoria que registra a lacuna.

O primeiro worker confirma root/branch, acesso e alvos antes de executar; retomadas conferem apenas condições mutáveis. Reuse a stack isolada, fixtures e comandos existentes conforme RUNTIME. Não lance canary separado nem crie sandbox/wrappers/cópias de dependências sem risco concreto e custo no orçamento da fase.

## Workflow

### 1. Descoberta e Determinação do Modo
1. Leia o `AGENTS.md` do projeto.
2. Identifique o modo de execução: **standalone** (invocado diretamente pelo usuário) ou **orquestrado** (child delegate invocado pelo manager).
3. Localize a feature/escopo e o ledger correto. Leia critérios, método e evidências pertinentes; consulte outros artefatos somente para resolver impacto ou lacuna, sem reler tudo por rotina.
4. No full novo, spec/soluções aprovadas e o plan candidato fundamentam a autoria conjunta do roteiro; a revisão do par vem depois. Em roteiro isolado, consuma as fontes existentes. No compacto, o roteiro já integra plan.

### 2. Formulação do Checklist / Validation Plan
Monte ou atualize o `Validation Plan` no ledger selecionado, observando a entrada compacta de RUNTIME. Use os próprios V# como matriz de cobertura dos cenários. Confronte pedido original, regras e pontos de entrada com os critérios recebidos. Encaminhe cenário omitido ao contrato de origem e complete o método no V# correspondente.

Inspecione os testes existentes e suas asserções para decidir quais reutilizar, fortalecer ou acrescentar. Identifique dados, ação, resultado, efeitos proibidos e a asserção que detecta um defeito concreto. Fundamente os valores esperados nas regras e exemplos do contrato. Escolha unitários para variações de regra, integração para contratos e efeitos entre componentes e E2E para as jornadas pela entrada habitual até o consumidor. Cada camada deve acrescentar uma comprovação relevante. Registre limitações de mocks e cobertura pelo comportamento efetivamente observado.

Ao definir um teste E2E, registre o propósito no V#:

- **Funcional** — verifica a jornada pela entrada habitual até o efeito recebido pelo consumidor na mesma execução.
- **De aceitação (BDD)** — comprova um AC# cujo resultado exige a jornada completa. Vincule um cenário executável Given/When/Then ao AC#, com os dados e a ação do critério e asserções para o resultado e os efeitos proibidos pertinentes. Siga a convenção de testes do projeto.

Quando o mesmo teste percorre a jornada e comprova o AC#, reutilize-o e registre ambos os propósitos. Se a jornada já existe, inspecione dados e asserções para decidir se basta reutilizar ou se é preciso fortalecer o teste. Critérios demonstráveis integralmente em uma camada menor podem ser testados nela. O requisito de prova real por jornada segue RUNTIME.

Cada V# deve conter os três pilares abaixo. Exemplos podem compartilhar um V# quando preservarem a identificação individual de dados, asserções e resultados.

1. **O que será validado:**
   - Descrição clara do comportamento, endpoint, componente visual, fluxo de usuário ou regra de negócio sendo validada.
   - Vínculo direto com o requisito EARS (`R#`) e critério de aceite (Dado/Quando/Então) da spec.
   - Para cada uso previsto, identifique quem consome a funcionalidade, sua entrada habitual e o efeito final que deve obter. Vincule as verificações intermediárias ao E2E correspondente.

2. **O que precisa ser feito:**
   - Roteiro passo a passo e comandos executáveis exatos. Quando afetar ambientes existentes, inclua no V# o estado anterior, a atualização e a primeira utilização conforme RUNTIME.
   - Para **Validação por API:** comandos `curl`/scripts com método HTTP, URL/endpoint, headers (autenticação, Content-Type), payload de request JSON, query params e parâmetros de rota.
   - Para **Validação E2E (incluindo Frontend):** passos do fluxo de interface (abertura de rota/URL, renderização de elementos UI, preenchimento de inputs, cliques em botões, disparo de ações assíncronas, navegação entre telas, validação de responsividade e comportamento visual).
   - Para **testes automatizados**, indique o comando exato. Em correções reproduzíveis, identifique o E2E versionado da entrada afetada e a asserção a conferir na base e no candidato, conforme a [coleta de evidência](../../references/RUNTIME.md#ambiente-e-coleta-de-evidência).

3. **O que precisa ser confirmado para passar com sucesso:**
   - Critérios de aceite objetivos e mensuráveis.
   - Resultado observado pelo consumidor nos cenários relevantes de sucesso e de falha. Confira o sinal esperado para cada cenário e, em caso de falha, se o diagnóstico corresponde à causa exercitada e ao contrato.
   - Assertividade no payload retornado (campos, tipos e valores obrigatórios).
   - Estado visual e DOM no frontend (componentes visíveis, mensagens de sucesso/erro renderizadas, estado reativo atualizado, ausência de erros no console do navegador).
   - Integridade de persistência (dados gravados corretamente no banco/armazenamento).

### 3. Revisão documental do roteiro

`author-review` encerra após revisar o roteiro, sem executar testes; `evidence-audit` vai somente à auditoria; apenas `execute` coleta evidência prática.

Roteiro novo/substantivamente alterado → leia [../jev/SKILL.md](../jev/SKILL.md) e aplique [artifact-review.md](../jev/references/artifact-review.md) à rubrica abaixo. Envie requisitos/AC, itens V#, passos e resultados esperados, agrupando julgamentos de cobertura em uma requisição. Confira comandos, paths, autorização e estrutura diretamente.

A consulta do plan compacto ou do par plan/validation full já cobre o roteiro; não a repita nesta skill. Ajuste isolado usa consulta apenas do alcance afetado: orquestrado retorna draft para o manager; standalone chama o helper. Preserve revisão válida; inconclusivos/indisponíveis usam reviewer independente e correções respeitam o orçamento da fase.

Depois da coleta prática, uma dúvida semântica sobre relato pode usar JEV consultivo, sem substituir o workflow-validator. Esse validador continua sem executar testes ou chamar o helper; verifica as evidências de forma independente. Aprovar o roteiro não promove V# a pass nem comprova E2E.

### 4. Coleta por worker

Na execução de mudanças, a prova prática precede a criação/atualização de testes de regressão, conforme RUNTIME. O roteiro pode ser planejado antes e testes existentes podem ser executados; falha ou bloqueio da prova retorna ao produtor em execute antes da escrita de testes. Planejamento e auditoria de evidências existentes não exigem nova implementação.

Nesta fase, colete o fluxo real e testes focados; não execute pipeline completo/suíte ampla, inclusive `act`, para preencher V# ou fechar lote. Esse gate pertence somente à preparação do PR ready; indisponibilidade dele não bloqueia a implementação/coleta funcional autorizada.

1. Selecione um lote de V# com ambiente/inputs estáveis e métodos autorizados. Reuse prova atual quando código, ambiente, escopo e método corresponderem ao aceite; não reexecute por troca de etapa.
2. Para itens sem prova suficiente, registre running e encaminhe ao worker conforme a [retomada em RUNTIME](../../references/RUNTIME.md#retomada-de-agentes), com write set, root, roteiro exato, resultado esperado e parâmetros do runtime. Ele confirma pré-requisitos e produz evidência sanitizada, sem corrigir produto nesta skill.
3. Registre os resultados como pending para conferência independente, com código/revisão, ambiente/config/dados, critérios, comando, artefatos e resultado. Identifique limites e falhas reais; HTTP 2xx isolado não comprova processamento.

### 5. Conferência independente do lote

1. Um workflow-validator que não implementou os itens confere o lote concluído, read-only, com parâmetros do runtime e contexto necessário. Nas correções, aplique a [retomada em RUNTIME](../../references/RUNTIME.md#retomada-de-agentes) ao lote.
2. Exija veredito positivo por task/V#, vinculado à prova e aos inputs atuais. No aceite final, entregue o pedido original e as decisões de escopo ao validator, com o diff se a entrega incluir alterações de produto. Ele aplica RUNTIME para conferir cada uso e as atualizações de ambientes existentes, inclusive quando o roteiro omitiu uma jornada.
3. Registre `pass` para a prova conferida, `fail` para resultado divergente e `blocked` para prova exigida indisponível. Consolide a rejeição e abra uma rodada corretiva da fase, agrupando os achados.
4. Quando o aceite abranger um PR, confira as [evidências publicadas no draft](../../references/RUNTIME.md#evidências-no-pr) a partir da URL recebida.

### 6. Falha e Revalidação

1. Persista causa observada, evidência, impacto e itens `V#` afetados; diferencie falha de produto, ambiente, dados, ferramenta e evidência insuficiente.
2. Alteração de produto exige handoff ao manager/`execute`, com task e write set dentro do escopo autorizado. Sem autorização de correção, registre `fail`/`blocked` e entregue o diagnóstico concreto; esta skill não cria um worker de correção de produto.
3. Após correção por execute, use a nova evidência/aceite se já cobrirem o fluxo afetado e os inputs atuais. Caso contrário, reexecute o menor E2E completo afetado e faça uma conferência do lote; preserve resultados não afetados.
4. Registre as rodadas da fase incluindo preparo, produto e revisão, mesmo com causas diferentes. Três rodadas são checkpoint de diagnóstico; continue as etapas autorizadas com progresso verificável. Somente limite explícito aplicável esgotado usa ceiling; pré-requisito externo/decisão ausente usa blocked. Siga RUNTIME e registre tempos observados na fonte de estado.

### 7. Fechamento e Sincronização
1. Na execução, marque `done` somente com todos os V# exigidos em `pass` e cobertura de cada uso do pedido confirmada no aceite independente. Resultado divergente fica `fail`. Uso exigido sem acesso ou prova fica `blocked`, com a causa e a coleta pendente.
2. Atualize `Updated: {YYYY-MM-DD HH:MM}` junto de uma alteração relevante de conteúdo, status ou evidência, conforme RUNTIME. Sem delta novo, preserve arquivo e data; fechamento ou sincronização por si não exigem gravação.
3. No modo standalone, apresente o relatório final consolidado ao usuário.
4. No modo orquestrado, retorne o `DELEGATION_RESULT` canônico ao manager chamador.

---

## Template de `validation.md`

```markdown
# {Feature} — Plano e Progresso de Validação

Status: draft | ready | running | done | fail | blocked | ceiling
Review: pending | approved | rejected | inconclusive
Review method: jev | independent | legacy
Review evidence: {revisão/inputs, checks diretos, consulta ou veredito | none}
Spec: ./spec.md
Plan: ./plan.md
Updated: {YYYY-MM-DD HH:MM}

> `Validation Plan` formulado **antes** de qualquer validação; `Validation Progress` rastreado item a item.
> Cada item contém: o que será validado, o que precisa ser feito e o que precisa ser confirmado para passar.

## Execution Context

- Ambiente/URL e conta/entidade de teste: {alvo autorizado}
- Fluxo por uso do pedido: {consumidor → entrada real → ação e dados → resultado final esperado}
- Ferramentas, acesso e efeitos autorizados: {prérequisitos}
- Correlação e referências: {request/run/entity ID e artefatos}

## Validation Plan

Os V# constituem a matriz de cobertura formulada conforme esta skill. Correlacione as etapas da mesma execução até o resultado final do consumidor.

### V1 — {Nome do item / Funcionalidade}

- **O que será validado:** {descrição do comportamento/funcionalidade, componente, endpoint ou fluxo afetado}
- **Requisito/AC:** {R#} ({AC Given/When/Then})
- **Fonte e cenário:** {história/regra, D#/C# e variação exercitada}
- **Dados de partida:** {valores concretos e estado inicial que distinguem o resultado correto}
- **Superfície:** API | Frontend/E2E | CLI | Integration
- **Teste e camada:** {path/nome existente ou proposto; reutilizar/fortalecer/acrescentar; unitário/integração/E2E e contribuição para o cenário; em E2E, funcional e/ou aceitação BDD com AC#}
- **Estado inicial (quando houver atualização):** {versão ou estado anterior suportado e dados representativos a preservar}
- **O que precisa ser feito:**
  - Passo 1: `{procedimento de atualização, quando aplicável / comando concreto / ação no front}`
  - Passo 2: `{ação do consumidor / verificação de estado}`
- **O que precisa ser confirmado para passar com sucesso:**
  - Resultado que o consumidor recebe — `{resultado esperado, incluindo o diagnóstico em caso de falha}`
  - Código de saída, quando aplicável — `{código esperado para o cenário}`
  - Status HTTP / Resposta API: `{ex: 200 OK com payload schema { id, status: "active" }}`
  - Estado visual / Frontend: `{ex: componente renderizado com texto X, sem erros no console}`
  - Persistência: `{ex: registro gravado na tabela Y com status Z ou dados anteriores preservados}`
- **Efeitos proibidos:** {efeitos vedados pela regra neste cenário ou não aplicável com motivo}
- **Asserções decisivas e defeito detectável:** {comparações concretas, fonte do esperado e erro de comportamento que faria cada uma falhar}
- **Evidência prevista:** {saída, estado ou artefato correlacionado à ação; resultado observado registrado em Validation Progress}
- **Fase/task produtora:** {Phase/task do plan.md ou standalone}

### V2 — Exemplo de filtro na API de pedidos

- **O que será validado:** Um cliente da API filtra pedidos por status. O contrato prevê rejeição de um status desconhecido.
- **Requisito/AC:** {R#/AC do filtro e da rejeição}
- **Superfície:** API
- **O que precisa ser feito:** Use uma conta de teste com dois pedidos conhecidos, A pago e B em aberto. Execute as duas requisições.
  - `curl -sS -i -H "Authorization: Bearer $token" "$base_url/api/orders?status=paid"`
  - `curl -sS -i -H "Authorization: Bearer $token" "$base_url/api/orders?status=unknown"`
- **O que precisa ser confirmado para passar com sucesso:** A primeira chamada retorna HTTP 200 e somente o pedido A. A segunda retorna HTTP 400 com o código de domínio `invalid_status`. Registre o status e o corpo observados em cada chamada.

### V3 — {Nome do item E2E / Frontend}

- **O que será validado:** Fluxo de ponta a ponta na interface do usuário (Frontend UI + integração Backend).
- **Requisito/AC:** R3/AC3.1. Dado A pago e B em aberto, quando o usuário filtra pagos e exporta pela tela, então o CSV contém somente A com os valores esperados.
- **Superfície:** Frontend/E2E
- **Teste e camada:** fortalecer o E2E existente para cobrir a jornada funcional e executar o cenário BDD de AC3.1 no mesmo teste.
- **O que precisa ser feito:**
  - Entrar pela tela usada pelo perfil previsto, executar a ação com os dados definidos e seguir até o resultado entregue. Por exemplo, aplicar o filtro e acionar **Exportar**.
- **O que precisa ser confirmado para passar com sucesso:**
  - Conferir o efeito contratado. No exemplo de exportação, abrir o arquivo baixado por esse clique e conferir os pedidos incluídos e excluídos pelo filtro.
- **Teste e asserção decisiva:** fortalecer o E2E que verifica apenas o download. Com A pago e B em aberto, filtrar pagos pela tela e conferir que o CSV baixado contém somente A, com os valores esperados. Essa comparação detecta um botão que ignora o filtro mesmo quando a API filtra corretamente.

## Validation Progress

Rastreamento item a item. O produtor de execute (main em direct ou worker em delegated) produz as evidências práticas e o subagent independente `workflow-validator` audita e confere cada item antes de promover para `pass`.

| Item | Superfície | Status | Evidência prática produzida | Conferido pelo workflow-validator |
|---|---|---|---|---|
| V1 — {Nome} | Integration | pending | pending | pendente |
| V2 — {Nome} | API | pending | pending | pendente |
| V3 — {Nome} | Frontend/E2E | pending | pending | pendente |

## Registro de Correções e Retestes (Fix & Re-validation Log)

| Item | Falha identificada | Correção aplicada (produtor) | Novo reteste | Veredicto Validator |
|---|---|---|---|---|
| - | Nenhuma falha até o momento | - | - | - |

## Regras de Promoção e Invalidação

- **Promoção:** um item só vira `pass` quando a evidência da execução demonstra o resultado esperado daquele critério e o `workflow-validator` confirma a correspondência.
- **Falha e Correção:** registre fail; mudança de produto exige handoff autorizado a execute e sua Validation Correction Reopen. Após correção, reabra os itens afetados e revalide.
- **Bloqueio:** uso exigido sem evidência ou item `pending`, `fail` ou `blocked` impede `Status: done`, conclusão do objetivo e merge.
- **Invalidação por impacto:** mudança substantiva em requisito/solução/método/código/ambiente reabre somente V# e aprovações dependentes. Sem prova de independência, considere os itens potencialmente afetados. Metadados e índices não invalidam o roteiro.
- **Limite de escrita:** na autoria conjunta, plan é owner exclusivo de plan.md e validation.md; na revisão isolada, esta skill escreve somente o roteiro. Progresso pertence ao principal de execução/validação; workers paralelos não editam este ledger.

## Resume Point

- Execution state: {plan.md; sem plan, este arquivo controla retomada/tempo/orçamento}
- Last completed item: {referência à fonte}
- Next item/blockers: {referência à fonte ou, standalone sem plan, ação/motivo exatos}
```

---

## Rubrica da revisão documental

Aplique artifact-review.md ao roteiro, separando checks diretos e julgamentos semânticos. O progresso de execução só é aprovado pelo workflow-validator, com evidência prática.

### Rubrica Obrigatória

Registre cada critério e sua fonte em `Review evidence`; a consulta cobre somente o roteiro, sem antecipar resultados de execução:

- [pass/fail] O roteiro cobre os cenários exigidos pelo pedido e pelas regras descobertas, inclusive se a spec omitiu um deles. Cada R#/AC# exigido tem V# que observa seu resultado final; inspecione se as asserções falhariam com o resultado incorreto. Marque `not-applicable` apenas para etapas comprovadamente fora do uso previsto, indicando o motivo. Registre a falta de acesso a uma borda exigida como bloqueio de execução.
- [pass/fail] Roteiro prévio para planejamento explícito, coleta standalone e full. Na implementação compacta autorizada, o registro mínimo de RUNTIME define método e resultado antes da primeira prova. A matriz completa e sua revisão são concluídas após fazer funcionar e antes do aceite final.
- [pass/fail] Cada V# tem fonte/cenário, dados concretos, ação, resultado, efeitos proibidos pertinentes e evidência prevista. O teste identificado foi inspecionado ou está marcado como proposto, com camada, asserções decisivas e defeito detectável. Os valores esperados derivam do contrato. Falhas exercitadas distinguem o diagnóstico esperado de outras causas.
- [pass/fail] Cada E2E tem propósito registrado. Para cada AC# que exige a jornada completa, o V# identifica o cenário executável Given/When/Then e as asserções correspondentes. Um teste que cobre ambos os propósitos pode atender aos dois.
- [pass/fail] Cobertura expressa de **API** e **E2E (incluindo Frontend)** quando aplicáveis ao escopo. Quando o diff afetar um ambiente existente, o roteiro exercita a atualização desde o estado anterior até o primeiro uso e verifica os dados pertinentes.
- [pass/fail] `Validation Progress` contém um registro por item `V#`, rastreando evidências práticas e status de conferência pelo `workflow-validator`.
- [pass/fail] `Status` corresponde aos resultados; `Updated:` registra a última alteração relevante, sem exigir data nova por revisão; nenhum `pass` sem veredito explícito positivo do validador.

Critério não atendido ou inconclusivo segue o encaminhamento de artifact-review.md. No full orquestrado, ajuste substantivo retorna ao autor; o manager persiste apenas metadados/veredito. Standalone, corrija somente o roteiro autorizado. Nova conferência cobre o delta e respeita orçamento da fase.

---

## Regras

- Status permitidos: `draft`, `ready`, `running`, `done`, `fail`, `blocked`, `ceiling`.
- Esta skill não corrige produto: em sua coleta própria, worker executa e validator audita. Execute pode fornecer evidência produzida diretamente por main quando elegível; ela exige o mesmo aceite independente e não deve ser repetida só por mudar de skill.
- Use o roteiro prévio do ledger selecionado. Na implementação compacta autorizada, aplique a entrada mínima e a conclusão da matriz conforme RUNTIME e a rubrica acima.
- A cobertura deriva dos usos previstos no pedido. Para documentação e instruções que alteram o comportamento de um agente, aplique RUNTIME.
- Uso pela interface exige navegador real com URL, ações, estado DOM e efeitos observados. Uso por API parte da requisição HTTP. CLI parte do comando público. Fluxos assíncronos seguem o gatilho contratado até o efeito final da mesma execução. Confira workers, banco e storage quando fizerem parte dessa jornada.
- Em mudanças visuais, vincule ao V# a captura ou o vídeo do fluxo real conforme a [coleta de evidência](../../references/RUNTIME.md#ambiente-e-coleta-de-evidência). Identifique ambiente/URL, ação e resultado esperado/observado. Para alterações sem efeito visual, justifique a mídia visual como `not-applicable` e apresente a saída pertinente.
- Redija tokens, cookies, credenciais, URIs e dados pessoais antes de persistir evidência.
- Evidência real obrigatória: "parece certo", leitura de diff ou resumo genérico não são evidências. Exija stdout/stderr relevante e sanitizado, exit codes, responses de API e confirmação de estado de tela.
- Falhas de produto retornam a execute para correção autorizada; depois, revalide os itens afetados. Não amplie escopo para obter aprovação.
- Sem promoção por silêncio: o `workflow-validator` deve aprovar positivamente cada item de forma inequívoca.
- No modo orquestrado: retorna apenas `DELEGATION_RESULT` e não executa validação inline.

---

## Skill Extraction

Receitas de validação repetitivas tornam-se skills de projeto:
- **Gatilho:** mesma sequência de validação/comandos repetida em ≥ 2–3 itens ou features.
- **Ação:** registre o candidato; extração exige task autorizada e write set próprio.
- Roda apenas no worktree principal, após merge, uma extração por vez.

---

## Checkpoint (obrigatório)

Antes do lote/handoff, registre o delta de V# na fonte selecionada. Retomada/tempo/orçamento ficam no plan quando existir; não duplique esses campos em índices. Leituras e atualizações administrativas não exigem nova revisão.

---

## Estado e Memória

- O ledger selecionado é a fonte dos V#; no full, validation.md guarda método/evidência e plan.md controla execução. Índices derivam esses resultados, sem duplicá-los como gates.
- O contexto retém apenas: diretório da feature, item atual em validação, blockers e próxima ação.
- Divergência entre contexto e arquivo: o arquivo sempre vence.

---

## Isolamento de Contexto

- Subagents (`worker`, `workflow-validator`, `reviewer`, `delegate`) recebem apenas o contexto mínimo necessário para sua tarefa específica.
- Nunca repasse conversas inteiras ou históricos de sessões passadas.

---

## Resposta Final

No encerramento standalone, respeite a intenção:

- `author-review`: status ready/blocked, roteiro, revisão documental, pré-requisitos e próxima ação; não declare testes executados.
- `evidence-audit`: referências auditadas e veredito, sem afirmar nova execução.
- `execute`: use o relatório abaixo de execução, correções/retestes via execute e evidências efetivamente obtidas.

Relatório do modo execute:

- **Sumário da Validação:** objetivo da validação e status consolidado (`done` | `fail` | `blocked`).
- **Checklist de Validações Executadas:** itens `V#` detalhando o que foi validado, passos executados e confirmações obtidas (API, E2E/Frontend, Testes).
- **Evidências Práticas:** comandos executados, exit codes, responses de API e validações visuais de UI registradas.
- **Relatório de Correções e Retestes:** problemas encontrados, correções aplicadas pelo worker e revalidações aprovadas pelo workflow-validator.
- **Veredito do Validador Independente:** confirmação explícita do `workflow-validator` atestando o sucesso de cada item.
- **Itens Abertos / Bloqueios:** blockers pendentes ou `nenhum`.

No **modo orquestrado**, substitua a resposta humana pelo envelope canônico `DELEGATION_RESULT`.
