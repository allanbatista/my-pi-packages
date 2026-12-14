# Contrato de runtime do workflow

Este arquivo define o contrato de colaboração do plugin, válido no Codex e no Claude Code. A seção [Equivalência entre runtimes](#equivalência-entre-runtimes) traduz as operações genéricas para as ferramentas de cada um.

## Equivalência entre runtimes

| Termo nas skills | Codex | Claude Code |
|---|---|---|
| Invocação `$my-feature-workflow:<skill>` | `$my-feature-workflow:<skill>` | `/my-feature-workflow:<skill>` |
| `AGENTS.md` do projeto | `AGENTS.md` | `CLAUDE.md` e os arquivos que ele importa; `AGENTS.md` quando existir |
| Delegar child com contexto mínimo | `spawn_agent({ task_name, message, fork_turns: "none", model, reasoning_effort })` quando o par explícito for exigido | Agent tool com `subagent_type` diferente de `fork` e `prompt` autocontido |
| Nome do child | `task_name` | `name` ou `description` |
| Continuar o mesmo child (correção, delta) | `followup_task({ target, message })` recebe apenas destino e mensagem e mantém modelo e esforço | `SendMessage` para o id ou nome do agente |
| Redirecionar child em execução | `send_message` | `SendMessage` |
| Aguardar resultado | `wait_agent({ timeout_ms })` | notificação automática de conclusão; não faça polling |
| Modelo e esforço por tarefa | `model`, `reasoning_effort` | `model`, `effort` |
| Consultar modelos e esforços disponíveis | Lista de modelos do runtime ou `model/list` no app server | Seleção de modelos e níveis oferecidos pelo provedor configurado |
| Navegador para prova de interface | Browser do Codex | navegador disponível na sessão (built-in browser, Claude in Chrome ou MCP de browser) |
| Google Drive e Google Docs | app Google Drive (`mcp__codex_apps__google_drive_*`): `search`, `list_folder`, `create_folder`, `copy_file`, `get_document`, `batch_update_document` e `export_file` | conectores Google Drive (`search_files`, `create_file` para pastas, `copy_file`, `download_file_content` para PDF) e Google Docs (`read_doc`, `update_doc`) |

## Entrada e isolamento

- A entrada do usuário é `$my-feature-workflow:<skill>`; texto produzido pelo agente não invoca outra skill.
- A sessão raiz escolhe as skills necessárias conforme pedido, estado e evidência; não há entry point ou controlador obrigatório. Managers de planejamento, execução, validação e incidente permanecem na raiz.
- Skills folha, workers, validadores e reviewers recebem somente o contexto mínimo da tarefa sem herdar o histórico da sessão.
- Use o perfil e as fontes de estado abaixo; não replique a mesma decisão em vários ledgers.
- Crie branches e worktrees locais automaticamente quando necessários a uma tarefa autorizada, inclusive a branch criada pelo helper. Antes de editar, prepare ou reutilize um worktree dedicado à tarefa. Use só uma branch se o worktree for inviável ou se o usuário pedir esse formato. Respeite restrições explícitas da tarefa e informe ao worker o checkout e a branch atribuídos.

## Escolha da próxima etapa

- Use diretamente a skill que resolve a necessidade atual. `manifest` coordena múltiplos artefatos de planejamento quando isso ajudar; `plan` pode ser usado diretamente. `execute` prioriza fazer funcionar; no compacto, inicializa o registro mínimo inline e implementa sem autoria/revisão documental prévia de rotina. Lacunas materiais precisam ser resolvidas antes dos efeitos dependentes. `validation` coleta/audita ou revisa um roteiro isolado conforme o pedido; `incident` e `ship-pr-to-deploy` atendem seus escopos específicos.
- Use [manager](../skills/manager/SKILL.md) quando o pedido for orquestrar a execução com subagentes e manter a produção delegada. Em retomadas, preserve os planos, responsáveis, evidências e contadores existentes.
- Não percorra todas as skills por rotina nem recrie etapas já satisfeitas. Lacuna de requisito, solução, plano, implementação, ambiente ou evidência vai ao menor responsável. A sessão raiz pode mudar a ordem dentro das dependências e da autorização existente.
- Pedido só de planejamento/revisão encerra nesse resultado. Pedido de implementação continua até o aceite aplicável, usando as etapas necessárias no mesmo trabalho; concluir um documento não encerra a implementação autorizada. Entrega externa segue sua autorização própria.
- A implementação aprovada inclui investigação, preparação, correções dentro do escopo, testes, E2E, build e acompanhamento do CI, sem pedir confirmação para continuar. Prossiga com as etapas necessárias já autorizadas enquanto houver progresso verificável; pergunte somente por decisão, acesso ou autorização indispensável ainda ausente.
- Autonomia de encaminhamento não dispensa contrato claro, pré-requisitos, validação independente, E2E aplicável ou orçamento. Em bloqueio/ceiling, registre causa e próximo passo; pergunte apenas pela decisão/autorização realmente ausente.

## Perfil proporcional

- `compact`: correção ou incremento localizado, com objetivo e aceite claros, sem nova decisão material de UX, contrato compartilhado/público, autorização, segurança, persistência/migração ou integração entre features. Registre o motivo em `plan.md`; dúvida material exige investigação e, se permanecer, `full`.
- `full`: alteração estrutural, múltiplas features dependentes, decisões materiais nas superfícies acima ou pedido explícito de planejamento completo. UX/Arch separados dependem dessas decisões, não da mera presença de frontend/backend.
- No `compact`, os documentos de planejamento são somente `plan.md` e `user-instructions.md`; logs, artefatos de evidência e registro operacional de incidente continuam permitidos no write set. Em implementação autorizada, execute registra pedido/autorização, resultado esperado, write set/owner e método real de prova para iniciar o trabalho. Plan ready, consulta JEV e disponibilidade do validator não são pré-requisitos para fazer funcionar. Complete o registro e a revisão documental aplicável após a prova de funcionamento, antes do aceite final. Pedido explícito de planejamento usa `../skills/plan/SKILL.md` e [COMPACT_PLAN.md](COMPACT_PLAN.md); não crie spec, manifest, UX, Arch ou validation redundantes.
- No `full`, mantenha os artefatos especializados aplicáveis. Um único autor de plan produz `plan.md` e o roteiro de `validation.md` na mesma passagem, usando o template/rubrica de validation como referência; a revisão documental do par usa uma requisição JEV. Validation continua responsável por coleta/auditoria e por ajustes isolados do roteiro. Ao retomar uma feature existente sem perfil, preserve full e seus registros; não migre nem refaça autoria aprovada. Descoberta de risco estrutural no compacto exige promoção a full, preservando histórico e provas válidas.
- A classificação não muda autorização: expansão de escopo, produção, destruição e publicação continuam exigindo autorização específica; não peça novamente a já concedida.

## Execução direta ou delegada

- `direct`: o agente principal pode implementar e coletar evidência de uma mudança compacta, localizada, com contrato/aceite aprovados, write set único sem outro editor e ambiente/método de teste definidos. Registre modo, motivo e `Owner: main` no plan antes de escrever. Não use esse modo para mudanças estruturais, migrações, operações produtivas/destrutivas ou trabalho que exija coordenação entre implementadores.
- `delegated`: use workers para os demais casos, para paralelismo necessário ou quando o usuário/projeto exigir. Nesse modo, o principal coordena e altera apenas os documentos de workflow; workers alteram produto dentro dos respectivos write sets.
- Nos dois modos, o produtor segue a ordem definida em [Ambiente e coleta de evidência](#ambiente-e-coleta-de-evidência). Um workflow-validator que não implementou os itens confere evidências e concede aceite final. O principal em direct nunca aprova a própria implementação. Ausência do validator bloqueia o aceite final, sem impedir implementação/coleta autorizadas; nunca substitua independência por JEV ou autoaprovação.
- Encaminhe a rejeição ao responsável atual pela tarefa ou ao main em `direct`. Para retomar ou redirecionar trabalho em `delegated`, aplique a [retomada de agentes](#retomada-de-agentes). Mudança de modo preserva código, provas, contadores e owners válidos, exige handoff sem editores concorrentes e não reinicia orçamento. Delegação opcional não reduz os critérios de qualidade ou as autorizações exigidas.

## Fontes de estado e aprovação

- `plan.md` é a fonte do estado de execução: tasks/lotes, modo, owners, blockers, orçamento e resume point. No compacto, também contém Validation Plan/Progress. No completo, validation.md é a fonte exclusiva de roteiro/resultados V#; coautoria não duplica esses registros. Cada documento mantém seu estado/revisão, podendo referenciar a mesma consulta do par.
- `manifest.md`, quando existir, é índice derivado. Objetivo integrado, dependências entre subfeatures, orçamento e aceite final ficam no plan responsável, com referências aos planos/ledgers das partes. Índice desatualizado é reconciliado sem reabrir autoria/testes por divergência administrativa; evidência ausente/inválida continua bloqueante.
- Na retomada de um `loop.md` legado, preserve-o como histórico e leia objetivo, DAG, pendências, contadores e provas de integração. Registre no plan responsável somente o estado necessário à continuação, referenciando a origem e preservando autorização, contadores e aceites válidos. Não exija a skill removida, não crie novos loop.md e não infira conclusão de um antigo status `converged` sem conferir suas fontes.
- O handshake documental é autor → requisição JEV, conforme [artifact-review.md](../skills/jev/references/artifact-review.md). O manager chama o helper diretamente, sem child para revisão de rotina; casos inconclusivos/indisponíveis usam reviewer independente. Após conferir a revisão e os checks diretos, persiste exclusivamente status, timestamp, campos de aprovação e evidência na folha. Não reinvoque o autor para isso; correção substantiva retorna ao autor.
- Novos artefatos usam `Review`, `Review method` e `Review evidence`. Aprovações legadas `Guardian` e o campo delegado `guardian` seguem a compatibilidade de artifact-review.md; preserve histórico e evidência válida, sem migração em massa.
- Atualizações de status, índices, timestamps e referências de evidência não invalidam o contrato aprovado. Mudança de requisito, solução, método, código ou ambiente invalida apenas os artefatos/critérios dependentes identificados; registre o impacto. Sem prova de independência, invalide o conjunto potencialmente afetado.
- Checkpoint registra o delta antes do lote/handoff. Leitura, inspeção read-only e passagem do tempo não o invalidam por si. Confira identidade/revisão dos inputs relevantes antes do aceite; reabra somente o trecho alterado. Não exija uma sequência literal de ferramentas.

### Datas de atualização dos documentos

- `Updated:`/`updated_at` registra a última alteração relevante do próprio documento: conteúdo, decisão, status, evidência, bloqueio ou ponto de retomada efetivamente novos ou alterados. Inicialize na criação e atualize junto desse delta, uma vez por gravação consolidada.
- Preserve a data e não regrave o documento quando não houver delta relevante. Leitura, revisão sem alteração, repetição de comando/veredito já registrado, troca de agente/etapa, pausa, retomada e passagem do tempo não justificam atualização. Ajustes apenas de formatação também preservam a data.
- Antes da revisão/handoff, persista somente deltas ainda não registrados. Não faça uma gravação separada só para a data, nem propague a data aos demais documentos ou índices sem mudança relevante neles. A data não é heartbeat nem prova de revisão; use o veredito e a evidência registrados.

## Delegação

Delegue pela ferramenta de colaboração do runtime (ver [Equivalência entre runtimes](#equivalência-entre-runtimes)). A mensagem do child declara papel, contexto mínimo, paths, write set, DoD e evidência exigida.

- Dê a cada child um nome derivado de feature, artefato/item, papel, tentativa e run/iteração; confira que não existe no registro antes de delegar. Use somente minúsculas, dígitos e `_`; exemplos: `delegate_task_a01`, `validator_task_a01`, `reviewer_task_a01`.
- Para lotes independentes, delegue todos os children antes de aguardar qualquer resultado, respeitando a capacidade disponível.
- Registre orçamento e checkpoints na mensagem e nos artefatos; não prometa um limite de turnos imposto pelo runtime. Vincule no acompanhamento existente o identificador de cada agente ao par solicitado e à confirmação disponível no runtime.
- Aguarde o resultado pelo mecanismo do runtime e identifique o child pelo remetente. Ausência de texto não é sucesso: reconstrua pelo artefato, diff e evidência.
- Para continuar ou redirecionar trabalho delegado, aplique a [retomada de agentes](#retomada-de-agentes).
- Mantenha um único agente ativo por par `papel + task` na tentativa atual, inclusive durante substituições.
- O manager grava um checkpoint por lote/handoff; relê somente fontes alteradas ou necessárias à decisão. Um lote independente pode compartilhar esse checkpoint.

## Papéis e modelos

| Papel | Responsabilidade |
|---|---|
| `delegate` | autoria de documentos de workflow |
| `worker` | implementação, correção e coleta prática de evidência |
| `workflow-validator` | read-only, aceite independente |
| `reviewer` / investigador | revisão ou diagnóstico complexo |

Respeite o modelo e o esforço exigidos pelas instruções aplicáveis do usuário e do projeto. Astra exige autorização explícita. Em toda delegação conduzida pela skill [manager](../skills/manager/SKILL.md), inclusive quando chamada por outro fluxo, defina e passe explicitamente ambos os parâmetros. Em delegações fora desse protocolo, passe os parâmetros especificados pelas instruções aplicáveis e deixe o runtime resolver o campo omitido.

Consulte o catálogo de modelos e esforços do runtime. Escolha pela complexidade, risco, ambiguidade e ferramentas exigidas pela próxima tarefa. Use a versão compatível mais recente da família escolhida, respeitando versões exigidas. Se a opção preferida estiver indisponível, escolha uma alternativa permitida e registre o motivo. Se o runtime não permitir passar o par exigido explicitamente ou se uma configuração exigida estiver indisponível, registre o bloqueio concreto.

| Tarefa | Modelo e esforço iniciais quando permitidos e disponíveis |
|---|---|
| Edição mecânica ou coleta com procedimento e resultado bem definidos | Luna, `low` |
| Correção localizada com inspeção visual da interface ou navegação | Terra, `medium` |
| Implementação com decisões de engenharia ou alterações entre camadas | Sol, `medium` |

Se o runtime devolver HTTP 429 ao manager como falha de um despacho ou de uma execução delegada, use no próximo despacho a família imediatamente superior disponível e autorizada na ordem Luna → Terra → Sol → Astra. Aplique a mesma regra se o novo despacho também retornar 429. Use a versão compatível mais recente da família de destino e mantenha o esforço quando suportado. Registre o 429 e a troca, aplicando a [retomada de agentes](#retomada-de-agentes) para preservar o trabalho. Se o modelo estiver fixado pelas instruções aplicáveis ou não houver família superior autorizada e disponível, registre o bloqueio. Um 429 que impede a sessão raiz de iniciar deixa a decisão fora do alcance da skill.

Os papéis são responsabilidades declaradas na mensagem do child. Instrua reviewers documentais e validadores a trabalhar em modo somente leitura e confira o diff. Use apenas os mecanismos de isolamento e permissões que o runtime oferece.

## Retomada de agentes

1. Antes de qualquer retomada ou redirecionamento que atribua trabalho, escolha modelo e esforço pela próxima tarefa conforme [Papéis e modelos](#papéis-e-modelos). Reduza o esforço ou escolha uma família mais leve quando a próxima ação exigir menos. Aplique o escalonamento acima quando a retomada decorrer de um HTTP 429 confirmado.
2. Continue ou redirecione apenas com o delta se o agente estiver disponível para a mesma tarefa e papel, o contexto ainda for útil e o par registrado para seu identificador coincidir com a escolha autorizada. Use a confirmação do runtime quando houver, inclusive se divergir do pedido. Na ausência dela, use o par explícito do despacho aceito, registrando que foi solicitado. Autorrelato ou configuração herdada ou implícita sem confirmação deixam o par desconhecido.
3. Nos demais casos, despache um novo agente com os parâmetros de [Papéis e modelos](#papéis-e-modelos) e contexto mínimo, sem herdar a sessão. Antes de transferir a escrita, confirme que o agente anterior encerrou sua atuação na tarefa. Passe papel, tarefa, checkpoint, checkout, limites, trabalho produzido, evidências válidas e próxima ação. Preserve as autorizações, os contadores e a independência da revisão e do aceite. Registre o motivo da troca, o par anterior quando conhecido e o novo despacho.

## Ambiente e coleta de evidência

- O produtor (main em direct ou primeiro worker em delegated) confirma root/branch, ferramentas, acesso e alvos antes de qualquer escrita. Em retomada, repete somente o que pode ter mudado. Divergência interrompe a operação; não crie um child exclusivo de canary.
- Reutilize o ambiente isolado da tarefa/worktree e os comandos existentes. Verifique portas próprias disponíveis, URLs, bancos/schemas, fixtures e outputs autorizados antes de iniciar serviços. Não toque ambientes alheios nem use dados compartilhados em testes destrutivos.
- Prefira mecanismos de isolamento já suportados pelo projeto. Sandbox próprio, cópia integral de dependências, wrappers de I/O e verificações globais de arquivos não são requisitos padrão: só os introduza se um risco concreto não puder ser controlado pelo ambiente existente, com método, write set e custo registrados no plano.
- Preparação tem resultado verificável e orçamento dentro da fase. Se revelar uma mudança de infraestrutura fora do escopo, registre a necessidade concreta; não transforme o preparo em uma feature implícita.
- Antes de iniciar qualquer correção, o produtor comprova o problema no estado anterior. Reproduza a falha pela entrada afetada ou confira um registro da ocorrência que demonstre o desvio, como um log correlacionado à operação. Registre as condições, o esperado, o observado e a referência à evidência. Sem prova, continue o diagnóstico. Se os meios disponíveis se esgotarem, registre o que falta e mantenha a correção bloqueada.
- Após implementar, prove o funcionamento no menor fluxo real aplicável. Em correções, confira o mesmo cenário que evidenciou a falha. Só então crie ou atualize e execute testes focados de regressão. O preparo indispensável e testes existentes podem apoiar o diagnóstico. Se a prova de funcionamento falhar, corrija e repita. Se estiver bloqueada, aguarde a prova para escrever testes. Nova alteração de comportamento exige nova prova antes de ajustar testes.
- Para cada uso do pedido, o E2E começa na entrada habitual do consumidor e acompanha a mesma execução até o resultado que ele recebe. Use a tela, API, comando ou gatilho previsto, inclusive quando a correção tocar apenas uma camada interna. Uma execução pode cobrir vários critérios se demonstrar cada efeito esperado. Para edições exclusivamente documentais, confira conteúdo final e diff. Se o comportamento alterado for o de um agente, observe suas ações e o resultado em uma sessão nova com um caso representativo.
- Em correções de comportamento reproduzíveis, versione ou reutilize o menor E2E automatizado que percorra a entrada afetada até o efeito observável. Execute o mesmo teste com entradas equivalentes na base afetada e no candidato. Registre as revisões, o comando e a saída que mostra a asserção falhando pelo defeito original e passando após a correção. Uma falha de preparo ou uma revisão indisponível deixa a comparação bloqueada com a causa observada.
- Na interface, capture a tela para mostrar um estado visual estável. Quando a ordem ou a duração da interação for essencial para demonstrar o efeito, grave um vídeo curto da ação ao resultado. Identifique revisão, ação e resultado na legenda. Para HTTP, CLI ou eventos, registre a entrada e a saída sanitizadas com o efeito final correlacionado.
- Se a mudança afetar schema, dados persistidos ou inicialização de ambientes existentes, cubra a atualização em um V#. Identifique e comprove o estado anterior suportado, com versão, schema, configuração e dados conforme o impacto. Em ambiente isolado ou expressamente autorizado, execute o procedimento informado ao consumidor, incluindo as etapas manuais exigidas pelo projeto. Na mesma execução, confirme a primeira utilização pela entrada habitual e a preservação dos dados pertinentes. Evidência que começa no ambiente já atualizado cobre somente esse estado. Registre os comandos que o consumidor precisa executar.
- Pipeline completo/suíte ampla, incluindo `act`, pertence somente ao gate anterior à promoção do PR de draft para ready, após funcionalidade, prova, testes e correções de revisão estabilizados. Não execute por task, commit, push, draft ou rodada corretiva. Reuse prova válida do mesmo candidato; falha bloqueia ready e retorna à correção funcional/focada antes de novo gate. CI automático pode ser inspecionado; não dispare/rerode por rotina durante implementação nem altere workflows/proteções. Checks obrigatórios continuam exigidos antes do merge; checks disparados somente por ready são acompanhados após a promoção.

## Legibilidade e manutenção

Em mudanças de código ou testes, compare a base com o candidato ao longo do fluxo afetado. Consulte também definições e consumidores relevantes fora do diff. Onde a regra mudaria, quem seria afetado e qual teste detectaria uma alteração incorreta?

- Siga a entrada até o resultado. Confira se nomes, unidades, condições e responsabilidades revelam a decisão. Identifique efeitos ou dependências de ordem ocultos e interfaces que expõem detalhes internos.
- Localize a fonte da regra. Procure cópias que precisariam mudar juntas e acoplamento de decisões independentes. Valores iguais por coincidência não justificam unificar políticas.
- Verifique se remover uma camada, opção, desvio ou trecho substituído preserva clareza, contratos e segurança. Exija benefício atual para abstrações e confira se os testes permitem mudar a implementação preservando o comportamento.

Reprove problemas introduzidos ou agravados pelo diff com impacto demonstrável na leitura, alteração ou verificação. Cite trecho, consequência concreta e correção mínima. Preferências de estilo, tamanho isolado e alertas automáticos não bastam. Registre problemas anteriores fora do escopo separadamente, sem exigir sua correção.

No parecer existente, registre **Legibilidade e manutenção** com `pass`, `fail` ou `blocked` e uma justificativa verificável por fluxo. Mesmo em `pass`, identifique onde a regra fica, qual consumidor depende dela e a proteção correspondente, reutilizando o V# quando possível. Use `fail` para problema comprovado e `blocked` quando faltar fonte indispensável. Dispense essa análise quando o diff não alterar código nem testes.

## Evidências no PR

- Quando a entrega incluir criar ou atualizar um PR, quem publica reúne as evidências no próprio draft. Relacione cada fluxo ao requisito e ao V# quando existir. Indique SHA, ambiente, entrada, esperado e observado. Inclua a saída sanitizada da execução, anexe a mídia ou vincule um artefato que o revisor consiga abrir. Para anexar imagens ou vídeos no GitHub, use `gh pr edit <número> --attach <arquivo>` quando disponível. Guarde os brutos fora do repositório.
- Em correções, mostre a falha na base e o mesmo cenário após a mudança. Identifique o teste de regressão por caminho, nome, camada e asserção decisiva. Inclua comando e resultados das execuções aplicáveis. Aceite extratos ou tabelas da execução que preservem revisões, saída da asserção, valores observados e IDs pertinentes ao critério. Os logs integrais podem ficar locais quando o material publicado já demonstra o resultado. Confira a cobertura automatizada, a prova do uso real e a atualização de ambientes existentes quando aplicável.
- Antes de concluir a entrega do draft, a validação ou revisão independente reabre o PR remoto e inspeciona, a partir dele, a saída publicada e cada anexo ou link necessário. Confere cenário, conteúdo e revisão contra o head atual. Registre URL, SHA e veredito no registro de aceite existente. Prova apenas local, inacessível ou de outro candidato sem validade demonstrada mantém a publicação pendente. O responsável atualiza o mesmo PR e o revisor confere os itens afetados.

## Aceite por lote e reutilização

- No registro compacto inline, associe cada cenário material a dados, ação, resultado, efeitos proibidos e V# correspondente. No aceite, confira as asserções e a cobertura contra o pedido original, não só contra o checklist planejado; suíte verde não preenche lacunas.
- Agrupe tasks concluídas com inputs estáveis em um lote de aceite. Faça exatamente uma conferência independente por lote/tentativa, com resultado explícito para cada task/V#. Em correções, confira que a evidência demonstra a falha antes da mudança e o resultado depois. O validator não pode ter implementado os itens; não promove itens ainda incompletos de outro worker.
- Uma rejeição volta ao produtor responsável. Para conferir o delta e a evidência afetada, encaminhe a tarefa à validação independente conforme a [retomada de agentes](#retomada-de-agentes).
- Evidência reutilizável identifica código conferido (SHA e diff/hashes relevantes se houver WIP), ambiente/configuração/dados de teste, escopo R#/V#, método/comando, resultado, artefatos inspecionáveis e aceite independente. Use identificação proporcional: lockfile/config e inputs relevantes, sem impor hash de toda a árvore de dependências.
- Só reutilize se esses inputs permanecerem válidos e o escopo cobrir o aceite atual. Alteração relevante, evidência não inspecionável, estado volátil incompatível ou cobertura insuficiente exige reexecução do menor fluxo completo afetado.
- O E2E da fase pode atender à raiz quando já comprovar todo o objetivo integrado. Merge, interação nova entre features ou ambiente diferente exige conferir impacto e executar a integração afetada. Aprovação por tarefa isolada nunca comprova automaticamente o objetivo inteiro.
- No aceite final, forneça ao validator o pedido original e as decisões de escopo. Se a entrega incluir alterações de produto, forneça também o diff do candidato. O validator identifica os usos por essas fontes e pelos pontos de entrada do produto, confere se algum ficou fora do roteiro e liga cada um à prova atual, da ação ao resultado. Uma borda exigida sem prova mantém o aceite bloqueado até o produtor completar a coleta. O antigo registro `Outcome Guardian` continua válido com essa cobertura; JEV não o substitui.
- O validator usa o diff para identificar quando o ambiente existente precisa ser atualizado, inclusive se a jornada estiver ausente do roteiro. Confere a evidência do estado anterior, dos comandos de atualização e do resultado no mesmo ambiente. Registre `blocked` quando faltar prova aplicável e `fail` se o procedimento informado produzir resultado divergente. Ambos impedem o aceite final.

## Tempo e orçamento da fase

- Registre no plano início/fim e duração observada de planejamento, preparação, implementação, testes e revisão. Use relógio/logs das execuções existentes; nenhum agent ou suíte extra só para medir. Diferencie tempo decorrido da fase, soma de tempo dos agentes e espera pelo usuário; não some trabalhos paralelos como tempo decorrido.
- Use três rodadas corretivas por fase como checkpoint de diagnóstico, não como teto nem expiração da autorização. Confira progresso verificável (nova evidência útil, hipótese relevante verificada ou critério de aceite atendido) e registre causa/próxima ação; continue dentro do escopo sem pedir autorização para mais rodadas. Inclua correções de autoria, preparo, implementação, testes e revisão, mesmo quando a causa mudar. Registre cada rodada uma vez com todos os achados conhecidos; despacho inicial e gravação administrativa não são rodadas corretivas.
- O orçamento raiz soma as rodadas das fases/subfeatures; não conte duas vezes uma mesma correção observada em gates diferentes. Preserve contadores em retomadas e trocas de owner, causa ou perfil.
- Limites explícitos de tempo, custo ou tentativas definidos pelo usuário e limites efetivos do ambiente/runtime prevalecem. Registre valor e origem no plano; sem limite explícito aplicável, use `Correction budget: none`. Antes de ultrapassar um limite, registre ceiling, diagnóstico e menor próximo passo; solicite ampliação somente se necessária e ainda não autorizada. A última rodada permitida pode concluir normalmente. Não reinicie contadores nem promova resultado incompleto.
- Para múltiplas features, o plan responsável agrega as rodadas únicas dos planos das partes, sem contar a mesma correção novamente na integração. Sem progresso, interrompa a repetição da mesma execução, investigue e mude a abordagem dentro do escopo. Só use blocked quando uma decisão, acesso, autorização ou condição externa impedir avanço seguro; continue partes independentes autorizadas. Não reexecute indefinidamente nem zere o orçamento ao trocar de skill.
- Na retomada de ceiling legado, confira a origem do limite. Um default de três rodadas criado pelo workflow é checkpoint; registre essa reclassificação e retome a etapa autorizada pendente, preservando trabalho, dados, evidências e contadores. Limite explícito do usuário ou do ambiente/runtime continua vinculante; origem não verificável exige esclarecer antes de ultrapassá-lo.

## Resultado e fail-closed

Children retornam, quando solicitados, um `DELEGATION_RESULT` com `status`, `artifact`, `review`, `questions`, `resume`, `blockers` e `evidence`. Autoria orquestrada retorna `review: pending`; o manager realiza a revisão. O envelope é apenas transporte: o manager confirma o estado no arquivo.

Na coautoria full, `artifact` lista plan.md e validation.md e o retorno identifica estado/revisão/pendências de cada documento. Um resultado único não promove um arquivo incompleto nem substitui a conferência do par.

- `ready` exige gates preenchidos, nenhuma decisão material pendente e revisão documental aprovada conforme artifact-review.md.
- `done` exige evidência prática e aceite independente positivo.
- `blocked`, `fail`, silêncio, status desconhecido ou divergência entre índice e artefato nunca promovem o workflow.
- Reviewers documentais e validadores não editam arquivos nem executam correções; produto é alterado apenas pelo produtor definido no modo de execução.

## Limites do runtime

- Sem as ferramentas de colaboração exigidas pela etapa, registre `blocked` no artefato; nunca simule independência inline. A consulta documental JEV não exige colaboração por si; autoria delegada, revisão independente quando necessária e aceite da execução continuam exigindo-a.
- Em delegated, managers editam somente documentos de workflow autorizados; produto pertence ao worker. A exceção direct é exclusiva da execução elegível por execute, com write set registrado e aceite independente; não amplia a escrita das skills de autoria ou auditoria.
- Worktrees paralelos devem usar isolamento real e write sets disjuntos, com um checkout dedicado por tarefa. Se o isolamento estiver indisponível, execute em sequência no checkout da tarefa. Reviewers documentais e validadores permanecem no checkout de leitura.
