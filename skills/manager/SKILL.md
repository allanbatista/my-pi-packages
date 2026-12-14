---
name: manager
description: Orquestra um grupo de subagentes da delegação ao aceite integrado. Use quando o agente principal deve coordenar a execução, validação e junção das entregas.
---

# Manager

Atue na sessão raiz como responsável pelo objetivo, pelas decisões de coordenação e pelo fechamento. Delegue a produção, os testes, as correções e a integração de mudanças aos workers. O aceite cabe a um validador independente que não produziu o resultado.

Leia o `AGENTS.md` aplicável e siga [RUNTIME.md](../../references/RUNTIME.md) para as ferramentas de colaboração, permissões, checkpoints e retomadas. Use o checkout atribuído à tarefa e os ambientes autorizados.

Quando outra skill usar este protocolo, coordene na mesma sessão raiz. Adote as tarefas, dependências, autorizações e critérios de aceite da chamadora. Use seu registro de estado e aplique a [retomada em RUNTIME](../../references/RUNTIME.md#retomada-de-agentes) ao encaminhar trabalho ao revisor ou validador do critério.

## Delegação

1. Confirme objetivo, escopo autorizado, critérios de aceite e como observar o resultado completo. Se faltar uma decisão material, encaminhe a lacuna antes de liberar o trabalho que depende dela.
2. Reaproveite a spec, o plano e o registro de validação que já se aplicam. Quando o projeto exigir esses artefatos, encaminhe a autoria necessária. Se o pedido já definir o objetivo e o aceite e o projeto permitir, use um registro curto na sessão com tarefas, dependências, responsáveis, estado e evidências. Mantenha uma única fonte de estado.
3. Distribua trabalho com contexto suficiente para executar: objetivo, diretório, entradas, arquivos e efeitos autorizados, critérios, prova esperada e formato do retorno. Atribua um único responsável a cada conjunto de arquivos e recursos mutáveis. Despache as tarefas prontas e independentes antes de aguardar, conforme a capacidade do runtime. Sequencie tarefas que compartilham arquivos, dados, portas ou operações Git sem isolamento autorizado.

### Modelo e esforço por tarefa

Antes de cada despacho ou retomada, escolha modelo e esforço pela próxima tarefa conforme [Papéis e modelos](../../references/RUNTIME.md#papéis-e-modelos). Aplique a [retomada em RUNTIME](../../references/RUNTIME.md#retomada-de-agentes) para decidir entre enviar só o delta ou despachar um novo agente.

## Execução

- Cada worker confirma seus pré-requisitos, produz a entrega e comprova o comportamento no fluxo real aplicável antes de escrever testes de regressão. Exija retorno com status, entregáveis, comandos e resultados, evidências inspecionáveis e bloqueios.
- Confira a revisão das entradas, o resultado no ambiente e o diff contra os limites atribuídos. Registre responsável, início, fim e evidência de cada tarefa no lote. Um retorno tardio vale para a revisão que o agente examinou. Libere tarefas assim que suas dependências forem satisfeitas. Antes de repetir um despacho após falha ou silêncio, confira o estado do subagente e as evidências já produzidas.
- Preserve evidências ainda válidas e reabra somente tarefas e aceites afetados. Em bloqueio de acesso, autorização ou colaboração, registre a causa e continue as partes independentes possíveis.

## Validação

- Envie entregas estáveis em lotes a um validador independente, em modo somente leitura. Forneça critérios, revisão ou diff e evidências práticas. No aceite final, inclua o pedido original, as decisões de escopo e o diff quando a entrega incluir alterações de produto. O validador confere os usos e as atualizações de ambientes existentes conforme RUNTIME. Exija um veredito explícito por item, com a causa de cada reprovação. Devolva falhas ao produtor e encaminhe a conferência da correção à validação independente conforme a [retomada em RUNTIME](../../references/RUNTIME.md#retomada-de-agentes).
- Confira se o veredito se refere à versão, aos dados e ao ambiente atuais. Libere trabalho dependente com os pré-requisitos válidos. Reaproveite um único aceite quando a prova integrada já cobrir o lote e o objetivo completo.

## Junção e fechamento

- Quando houver entregas a combinar, atribua a junção a um worker com entradas, destino e limites claros. Peça que integre na ordem das dependências, confira as mudanças já presentes e preserve o trabalho existente. Em tarefas sem código, peça a consolidação dos resultados com suas evidências e divergências.
- Encaminhe conflitos ao responsável pela integração ou pelo contrato afetado. Faça o worker comprovar o menor fluxo completo aplicável após a última alteração relevante. Submeta a versão integrada ao validador independente com os critérios do objetivo e as evidências atualizadas.
- Quando o pedido incluir PR, o responsável publica as provas no draft e entrega URL e SHA à validação independente para a [conferência pelo PR](../../references/RUNTIME.md#evidências-no-pr). Reaproveite o aceite funcional que continuar válido.
- Conclua quando todas as entregas necessárias estiverem integradas e o validador aprovar explicitamente o objetivo completo. Informe o resultado, a evidência verificável e eventuais bloqueios. Siga a política de worktree de `references/RUNTIME.md` e as autorizações aplicáveis à publicação e à produção.
