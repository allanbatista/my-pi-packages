# Revisão documental via JEV

Use com [../SKILL.md](../SKILL.md) para revisar `spec`, `ux`, `arch`, `plan` e o roteiro de `validation`. Substitui o subagent documental de rotina por uma requisição; não substitui descoberta, execução de testes, `workflow-validator`, revisão de código ou aceite final/E2E.

## Responsabilidade e entrada

- No modo orquestrado, o autor entrega `draft` e o manager faz a consulta. Standalone, a própria skill chamadora a executa. Não crie um child só para chamar JEV.
- Confira primeiro autorização, decisões materiais, fontes, paths, schemas, referências, dependências e write sets com as ferramentas apropriadas. Falha objetiva ou decisão ausente mantém `draft`/`blocked`, mesmo com sinal favorável do JEV.
- Leia a rubrica da skill autora. Separe os checks verificáveis diretamente dos julgamentos semânticos; cubra todos os critérios aplicáveis. Exclua da consulta a exigência autorreferente de aprovação e resultados de testes ainda não executados.
- Envie o pedido literal, decisões aprovadas, conteúdo atual do artefato e trechos das fontes necessários para a rubrica. Paths sozinhos não dão acesso aos arquivos. Não substitua fontes por conclusões do autor nem omita contradições conhecidas. Contexto insuficiente exige coleta ou revisão independente.
- Aplique a aprovação permanente da skill JEV. Se faltar chave ou serviço, use a revisão independente abaixo. Remova segredos e dados não autorizados.

## Uma requisição por revisão

Converta cada critério semântico em perguntas `noul` atômicas, com polaridade favorável: probabilidade alta sempre significa critério atendido. Agrupe perguntas independentes sobre o mesmo artefato ou pacote de coautoria na mesma requisição. Separe requisitos/decisões quando uma resposta global esconder uma lacuna.

No full, plan.md e validation.md formam um pacote de coautoria: envie ambos, as fontes e as duas rubricas. Identifique as perguntas por artefato/critério e inclua a correspondência entre tasks, requisitos e V#. Uma única consulta pode revisar os dois documentos sem esperar plan aprovado para escrever o roteiro. Registre em cada um sua revisão, inputs e critérios, referenciando o mesmo ID de consulta; não replique o roteiro nem o progresso. Cada documento precisa atender seus critérios, e a execução exige o par apto. Critério compartilhado pendente afeta ambos; uma média não compensa falha do outro arquivo.

Em retomada, preserve aprovações independentes válidas: só revise os critérios afetados e a consistência entre os documentos quando houver impacto. Não reavalie o par só porque os arquivos foram escritos separadamente no legado. Correções da mesma rodada do par contam uma vez no orçamento da fase.

Exemplo mínimo de payload, a adaptar às fontes e à rubrica reais:

```json
{
  "state": {
    "request": "Renomear o botão Enviar para Salvar, mantendo a ação atual.",
    "artifact": "Alterar o rótulo Enviar para Salvar. Conferir na tela que o clique mantém a ação existente."
  },
  "questions": {
    "coverage": {
      "type": "noul",
      "instructions": "O plano em `artifact` cobre o resultado solicitado em `request`?"
    },
    "observable_acceptance": {
      "type": "noul",
      "instructions": "O plano em `artifact` define uma verificação observável do resultado de `request`?"
    }
  }
}
```

Execute o helper de `../SKILL.md` com `--request -` ou arquivo dentro do write set. `--validate-only` confere o payload sem rede, mas não produz revisão. Mencionar o nome da skill não realiza a requisição.

## Política e encaminhamento

Fixe a política antes da consulta. Para revisão documental, o padrão provisório é `noul >= 0.9` favorável, `noul <= 0.1` desfavorável e valores intermediários inconclusivos, por pergunta. Calibração própria pode substituir esses cortes, registrando a política antes da execução. Os valores não representam precisão medida e não autorizam decisões de produto, segurança ou entrega.

| Resultado | Encaminhamento |
|---|---|
| Todos os critérios favoráveis, checks diretos aprovados e nenhuma decisão/evidência material pendente | Manager/skill chamadora registra `Review: approved` e pode promover somente o documento a `ready` |
| Critério desfavorável | `Review: rejected`; autor inspeciona o critério e as fontes para corrigir o defeito ou encaminhar divergência à revisão independente |
| Faixa intermediária, evidência insuficiente, resposta inválida, erro ou consulta indisponível | `Review: inconclusive`; revisão independente do alcance pendente |

Não use média para compensar um critério reprovado; `score`/`choice` não substituem esta política. JEV não explica falhas: registre o critério e a probabilidade, e atribua diagnósticos somente às fontes inspecionadas pelo agente. Contradição factual conhecida impede aprovação mesmo com probabilidades altas.

A revisão independente usa um `reviewer` que não escreveu o artefato, read-only, com parâmetros de RUNTIME. Ele recebe rubrica, revisão atual e fontes, sem veredito esperado nem probabilidades do JEV como orientação. Seu veredito fundamentado resolve a pendência, inclusive uma divergência com JEV; registre o método `independent` e a relação com a consulta anterior. Sem reviewer disponível, mantenha `blocked`, sem autoaprovação.

Não repita a mesma consulta até obter aprovação. Nova chamada exige mudança relevante no artefato, critérios ou evidência; erro transitório usa o encaminhamento independente. Correções respeitam o orçamento da fase, sem contador paralelo para JEV. Reuse aprovação enquanto os inputs e a cobertura continuarem válidos.

## Registro e compatibilidade

No próprio artefato autorizado, use:

```text
Review: pending | approved | rejected | inconclusive
Review method: jev | independent | legacy
Review evidence: {revisão/inputs, checks diretos, critérios, referência da consulta ou veredito}
```

Identifique o conteúdo conferido por SHA/diff ou hash dos inputs relevantes, excluindo metadados administrativos da revisão. Registre perguntas, fontes, política, ID/modelo efetivo, probabilidades e custo da resposta, sem segredos. O registro identifica a versão julgada; não exige um arquivo ou ledger adicional.

Artefatos existentes com `Guardian`, `Artifact Guardian`, `Guardian Review` ou `Guardian evidence` podem reutilizar a aprovação como `legacy` quando revisão, evidência e cobertura forem verificadas. Preserve o histórico; adote `Review` na próxima mudança substantiva, sem migração em massa ou nova consulta só para renomear campos. Resultado delegado antigo `guardian` é alias de `review`; valores conflitantes exigem reconciliação na fonte, nunca promoção automática.

`Review: approved` aprova o documento/roteiro. `pass`, `done`, conclusão do objetivo, merge e deploy continuam dependendo dos checks e do aceite independente aplicáveis, com evidência real.
