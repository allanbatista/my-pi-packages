# my-pi-packages

Pacote do Pi com o porte completo do plugin `my-feature-workflow` (Codex/Claude Code): 18 skills em português, selecionadas pelo agente conforme a tarefa, com planejamento proporcional (`compact`/`full`), revisão documental e de código via JEV, execução direta ou delegada com aceite independente, incidentes, worktrees isolados, RFCs em Google Docs e entrega até deploy.

As skills preservam o conteúdo e o contrato do plugin de origem. No Pi, cada skill é invocada como `/skill:<nome>`; no Codex, pela invocação original `$my-feature-workflow:<nome>`. Os metadados de plugin (`.codex-plugin/` e `.claude-plugin/`) e os arquivos `agents/openai.yaml` de cada skill também foram portados. O contrato de runtime compartilhado fica em `references/RUNTIME.md` e o template do perfil compacto em `references/COMPACT_PLAN.md`.

## Instalação

Use `scripts/install.sh` para instalar/reconciliar, atualizar, listar ou remover o pacote local no Pi. Por padrão o escopo é o usuário (`~/.pi/agent/settings.json`); com `--local` o script grava no projeto atual (`.pi/settings.json`, com `--approve`).

```bash
# Instalar/reconciliar no usuário
./scripts/install.sh

# Instalar/reconciliar no projeto atual
./scripts/install.sh --local

# Atualizar/reconciliar o pacote local
./scripts/install.sh update
./scripts/install.sh update --local

# Listar pacotes configurados
./scripts/install.sh status

# Remover do escopo escolhido
./scripts/install.sh remove
./scripts/install.sh remove --local

# Experimentar sem instalar (aceita args extras após --)
./scripts/install.sh try -- -p "Liste as skills disponíveis"
```

Equivalentes manuais do CLI Pi:

```bash
pi install /home/allan.batista/Workspaces/allanbatista/my-pi-packages
pi -e /home/allan.batista/Workspaces/allanbatista/my-pi-packages
```

Como o pacote é um source local, `update` apenas reconcilia a declaração nas configurações do Pi; o conteúdo é lido direto do disco. Depois de alterar arquivos do pacote, rode `/reload` na sessão Pi aberta ou reinicie o Pi. O script não executa `git pull`.

## Dependências

O pacote não declara agentes, extensões nem settings próprios do Pi: expõe apenas `skills/`. O conteúdo portado segue o contrato de colaboração de `references/RUNTIME.md` (Codex e Claude Code) e pode ser usado diretamente no Pi pelas skills; para trabalho delegado, use o runtime de subagentes disponível na sessão.

### Ferramentas de sistema

| Ferramenta | Uso |
|---|---|
| CLI Pi | execução das skills e descoberta via `/skill:<nome>` |
| `python3` | scripts das skills (`skills/jev/scripts/*.py`, `skills/worktree/scripts/*.py`) |
| `node` + SDK TypeScript | extração AST de código TypeScript em `skills/jev/scripts/review_code_ts.cjs` (`--typescript-module` ou instalado no repositório avaliado) |
| `git`, `mkworktree` e `rmworktree` | operações de worktree isolado em `skills/worktree/scripts/wt.sh` (os helpers ficam no `PATH` ou em `~/Apps/bin`) |
| `gh` (GitHub CLI) | PR, revisão, CI, merge, tags e GitHub Release em `ship-pr-to-deploy` |
| Conectores Google Drive e Google Docs | criação, cópia, edição e exportação de RFCs em `rfc` |

### Variáveis de ambiente

| Variável | Uso |
|---|---|
| `OPENROUTER_API_KEY` | skill `jev`: requisições ao endpoint de decisões do TypeSafe JEV via OpenRouter |
| `JEV_TYPESCRIPT_MODULE` | caminho opcional do SDK TypeScript para os testes de `review_code_ts.cjs` |

### Desenvolvimento

- `node`/`npm`: testes do pacote (`npm test`, `npm run test:pi`).
- `npx skills-ref`: validação de cada skill, executada por `scripts/validate.sh`.

## Extensões

Nenhuma. O pacote não declara `pi.extensions` nem `omp.extensions`; os antigos agentes, extensões e playbooks específicos do Pi foram removidos para manter o padrão do plugin portado.

## Skills

| Skill | Invocação no Pi | Uso |
|---|---|---|
| `arch` | `/skill:arch` | Decisões estruturais de arquitetura, contratos, persistência e integração |
| `compact-instructions` | `/skill:compact-instructions` | Compacta instruções de contexto preservando efeito e regras |
| `execute` | `/skill:execute` | Investiga, coordena e executa mudanças em modo direct ou delegated |
| `incident` | `/skill:incident` | Manager de incidente: descoberta, investigação, correção, deploy e monitoramento |
| `jev` | `/skill:jev` | Decisões tipadas, probabilidades, revisão documental e review semântico com AST |
| `manager` | `/skill:manager` | Orquestra subagentes da delegação ao aceite integrado |
| `manager-repetitive-work` | `/skill:manager-repetitive-work` | Cria/evolui a skill do projeto a partir de falhas e métodos comprovados |
| `manifest` | `/skill:manifest` | Orquestra o planejamento compacto ou completo conforme o risco |
| `meeting-minutes` | `/skill:meeting-minutes` | Redige atas em Markdown com resumo, decisões e To Do |
| `organize-agents` | `/skill:organize-agents` | Reorganiza `AGENTS.md` em guias e skills do projeto |
| `plan` | `/skill:plan` | Cria plano compacto ou `plan.md` + `validation.md` juntos no full |
| `rfc` | `/skill:rfc` | Cria RFCs curtas como Google Docs no Drive, com revisão independente |
| `ship-pr-to-deploy` | `/skill:ship-pr-to-deploy` | Entrega o PR até deploy e GitHub Release com revisão paralela |
| `spec` | `/skill:spec` | Cria/revisa `spec.md` e registra a instrução literal em `user-instructions.md` |
| `stakeholder-doc` | `/skill:stakeholder-doc` | Gera DOCX de uma página para alinhamento com stakeholders |
| `ux` | `/skill:ux` | Decisões materiais de fluxo, estados, interação e acessibilidade |
| `validation` | `/skill:validation` | Planeja, executa ou audita validações com aceite independente por lote |
| `worktree` | `/skill:worktree` | Inspeciona ou executa operações em Git worktrees isolados |

## Estrutura

- `skills/{skill}/SKILL.md`: instruções da skill, com `agents/openai.yaml` e scripts/referências próprios quando existirem.
- `references/RUNTIME.md`: contrato de runtime, perfis, delegação, checkpoints, retomada e evidências.
- `references/COMPACT_PLAN.md`: template e regras do perfil compacto.
- `.codex-plugin/plugin.json` e `.claude-plugin/plugin.json`: manifestos do plugin portado.
- `scripts/validate.sh`: validação de estrutura, frontmatter, referências e `skills-ref`.
- `test/`: testes de estrutura, scripts JEV/worktree e descoberta das skills no Pi.

## Validação

```bash
./scripts/validate.sh   # estrutura, frontmatter, referências e skills-ref
npm test                # testes de estrutura, scripts e descoberta via RPC do Pi
npm run test:pi         # exige CLI pi e confirma a descoberta das 18 skills
```
