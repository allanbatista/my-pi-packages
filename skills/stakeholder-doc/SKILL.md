---
name: stakeholder-doc
description: Cria um DOCX de uma página para alinhar uma funcionalidade com stakeholders, em linguagem simples e alto nível, com imagens ou diagramas quando ajudarem. Use para documento de alinhamento, resumo de funcionalidade ou spec executiva para compartilhar; a spec técnica do workflow pertence a `spec`.
---

# Alinhamento de funcionalidade com stakeholders

Transforme o contexto disponível em um documento curto, direto e compreensível por pessoas sem conhecimento técnico. O leitor deve entender o que a funcionalidade faz, para quem, por que importa e como será usada.

## Contrato de saída

- Entregue um arquivo `.docx` real e editável, pronto para compartilhar, com uma página por padrão. Instruções explícitas de formato, extensão ou modelo do usuário prevalecem.
- Escreva em pt-BR, com frases curtas, palavras comuns e foco no negócio. Explique termos de domínio indispensáveis; evite siglas e detalhes de implementação.
- Use aproximadamente 250–400 palavras como orçamento de escrita, reduzindo quando houver ilustração. A contagem de páginas renderizadas é a verificação final.
- Esta skill cria o documento de comunicação. Não exige `.features`, planejamento completo, revisão documental JEV ou aprovação técnica; não altera `spec.md`, código nem status do workflow.
- Compartilhar significa preparar o arquivo para o usuário. Enviar a terceiros, publicar ou mudar permissões exige pedido explícito.

## Preparar o conteúdo

1. Identifique a funcionalidade no pedido e na conversa. Leia materiais indicados pelo usuário e, se já houver uma feature associada, apenas os documentos necessários para entender o comportamento e o escopo.
2. Extraia problema, público, comportamento esperado, regras essenciais e benefício. Preserve decisões recentes e diferencie o que existe hoje do que está proposto. Não transforme intenção em funcionalidade já entregue.
3. Quando faltar informação que impeça explicar a funcionalidade sem inventar, faça uma pergunta objetiva sobre essa lacuna. Detalhes dispensáveis podem ser omitidos; decisões de produto ainda abertas podem aparecer como pontos a alinhar.
4. Não invente prazos, responsáveis, métricas, integrações, garantias ou aprovação dos stakeholders. Benefícios previstos devem ser apresentados como expectativa, sem promessas numéricas sem fonte.

## Compor a página

Adapte os blocos abaixo ao contexto; combine ou omita os opcionais para manter a leitura fluida. Não reproduza a estrutura de uma especificação técnica.

| Bloco | Conteúdo esperado |
| --- | --- |
| Título | Nome claro da funcionalidade, compreensível sem contexto anterior. |
| Resumo e objetivo | Duas ou três frases: o que será possível fazer, quem se beneficia e qual problema resolve. |
| Como funciona | Um parágrafo curto ou três a cinco passos com ação do usuário e resultado observado. Inclua um exemplo cotidiano somente se ajudar. |
| Regras e limites relevantes | Apenas condições de uso, restrições ou fronteiras de escopo que mudem a expectativa do leitor. Omitir se desnecessário. |
| Benefício esperado | Uma ou duas frases sobre a melhoria na rotina ou no resultado do negócio. Pode ser integrado ao resumo. |
| Pontos a alinhar | Opcional, com até três decisões realmente abertas. Não crie pendências nem solicite aprovação por padrão. |

Evite requisitos EARS/Gherkin, endpoints, schemas, nomes internos de serviços, backlog, plano de implementação e jargão de engenharia. Um detalhe técnico só entra quando muda uma decisão de negócio, traduzido em seu efeito prático.

## Gerar o DOCX

1. Se a skill `documents` estiver disponível no catálogo da sessão, leia seu `SKILL.md` e siga o fluxo de criação e renderização. Resolva seus recursos pela localização atual, sem fixar caminhos de cache ou versões nesta skill.
2. Sem essa skill, use `python-docx` ou outra ferramenta disponível que produza DOCX válido, mantendo a mesma revisão visual. Verifique as ferramentas antes de prometer o arquivo; a ausência de dependência deve ser informada, sem substituir silenciosamente o DOCX por Markdown ou PDF.
3. Preserve um modelo fornecido. Sem modelo, use página vertical, título destacado, estilos de título e parágrafos do Word, corpo de 11–12 pt, margens confortáveis e espaçamento consistente. Evite capa, sumário e elementos decorativos que consumam a página.
4. Mantenha o texto editável. Use listas somente para sequência ou itens paralelos e tabelas somente para comparações reais; não monte a página inteira como imagem ou tabela.
5. Salve no destino indicado. Sem destino, use `output/docs/<nome-da-funcionalidade>-alinhamento.docx`, relativo ao diretório de trabalho. Preserve arquivos existentes, criando outro nome quando a atualização não tiver sido solicitada.

## Imagens e diagramas opcionais

- Inclua uma ilustração somente quando ela simplificar uma relação, sequência ou comportamento difícil de explicar em poucas frases. Um documento apenas textual é adequado quando já for claro.
- Prefira uma imagem fornecida ou um diagrama simples do fluxo de uso, com poucos elementos e rótulos do negócio. Não use um diagrama de arquitetura como substituto do fluxo percebido pelo usuário.
- Renderize o diagrama e incorpore a imagem ao DOCX; código Mermaid, links externos ou marcadores de posição não substituem a figura. Preserve proporção, legibilidade e uma breve descrição alternativa.
- Confirme que setas, rótulos e exemplos representam o comportamento informado. O texto deve continuar compreensível sem a figura. Corte repetições para acomodá-la na mesma página.

## Validar e entregar

1. Releia o conteúdo comparando-o às fontes: objetivo, público, fluxo, regras e limites devem ser fiéis, sem transformar hipóteses em fatos ou omitir condições que mudem o entendimento.
2. Renderize a versão final e inspecione visualmente todas as páginas. Com `documents`, use `render_docx.py`; sem ela, use um conversor DOCX para PDF disponível e autorizado, conferindo a contagem de páginas e as imagens renderizadas.
3. Confirme uma página, salvo pedido diferente, e verifique acentos, legibilidade, cortes, sobreposições e ilustrações. A extração de texto ou o XML do arquivo não comprovam a diagramação.
4. Se passar de uma página, elimine redundâncias e detalhes secundários, preservando regras essenciais. Não encolha a fonte para forçar o encaixe. Renderize novamente após a última alteração.
5. Se geração ou renderização estiverem indisponíveis, informe o pré-requisito ausente e mantenha a entrega pendente. Não declare o documento revisado visualmente sem inspecioná-lo.
6. Entregue um link para o DOCX final e uma frase sobre o conteúdo. PDFs e imagens usados na revisão ficam como intermediários, salvo solicitação do usuário.
