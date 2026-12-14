# Repository Guidelines

## Project Structure & Module Organization

Este repositório (`my-pi-packages`) é um **pi package** instalável com `pi install <path>` ou `pi -e <path>`, com o porte completo do plugin `my-feature-workflow` (Codex/Claude Code).

- `package.json`: manifesto do pi package (`name`, `keywords: ["pi-package"]`, `pi.skills: ["./skills"]`), sem extensões/agentes próprios.
- `skills/{skill-name}/SKILL.md`: 18 skills portadas com nomes kebab-case sem prefixo (`spec`, `ux`, `arch`, `plan`, `validation`, `execute`, `manager`, `incident`, `jev`, `rfc`, `worktree`, etc.).
- `skills/{skill-name}/references/` e `scripts/`: recursos próprios da skill (`jev` e `worktree` têm scripts e testes; cada skill mantém `agents/openai.yaml`).
- `references/RUNTIME.md`: contrato de runtime, perfis, delegação, checkpoints, retomada e evidências (Codex/Claude Code).
- `references/COMPACT_PLAN.md`: template do plano compacto.
- `.codex-plugin/plugin.json` e `.claude-plugin/plugin.json`: manifestos do plugin portado.
- `scripts/install.sh`: helper de instalação/atualização (`install`, `update`, `status`, `remove`, `try`; `--local` para `.pi/settings.json`).
- `scripts/validate.sh`: validação de estrutura, frontmatter, referências e `skills-ref`.

Não misture arquivos de uma skill com outra. Se criar ou alterar uma skill, preserve o padrão do plugin de origem e use um diretório próprio em `skills/{skill-name}/`.

## Entry Point & Invocation

Não há controlador obrigatório: a sessão raiz escolhe as skills necessárias conforme pedido, estado e evidência. No Pi, a invocação do usuário é `/skill:<nome>` (ex.: `/skill:spec`, `/skill:plan`, `/skill:execute`, `/skill:validation`). O conteúdo portado mantém a sintaxe Codex/Claude Code (`$my-feature-workflow:<skill>` / `/my-feature-workflow:<skill>`) descrita em `references/RUNTIME.md`.

| Skill | Invocação no Pi | Uso |
|---|---|---|
| `spec` | `/skill:spec` | Especificação de produto, DoD, clarificações e `user-instructions.md` |
| `ux` | `/skill:ux` | Usabilidade e fluxos (quando houver decisão material de UX) |
| `arch` | `/skill:arch` | Arquitetura e contratos (quando houver decisão estrutural) |
| `plan` | `/skill:plan` | Plano compacto ou `plan.md` + `validation.md` no perfil full |
| `rfc` | `/skill:rfc` | RFC curta como Google Doc no Drive, com revisão independente |
| `validation` | `/skill:validation` | Roteiro e aceite independente por lote |
| `manifest` | `/skill:manifest` | Orquestra o planejamento proporcional ao risco |
| `execute` | `/skill:execute` | Investiga e executa em modo direct ou delegated |
| `manager` | `/skill:manager` | Orquestra subagentes até o aceite integrado |
| `manager-repetitive-work` | `/skill:manager-repetitive-work` | Cria/evolui skill do projeto a partir de falhas e métodos comprovados |
| `incident` | `/skill:incident` | Incidente: descoberta, investigação, correção, deploy e monitoramento |
| `ship-pr-to-deploy` | `/skill:ship-pr-to-deploy` | PR, revisão, CI, merge, deploy e GitHub Release |
| `jev` | `/skill:jev` | Decisões tipadas, revisão documental e review semântico com AST |
| `worktree` | `/skill:worktree` | Operações e inspeção de Git worktrees isolados |
| `compact-instructions` | `/skill:compact-instructions` | Compacta instruções preservando regras |
| `organize-agents` | `/skill:organize-agents` | Reorganiza `AGENTS.md` em guias e skills do projeto |
| `meeting-minutes` | `/skill:meeting-minutes` | Atas de reunião em Markdown |
| `stakeholder-doc` | `/skill:stakeholder-doc` | DOCX de uma página para stakeholders |

## Build, Test, and Development Commands

```bash
# Validar estrutura, referências e skills (stdout only)
./scripts/validate.sh

# Testes automatizados do pacote (estrutura, scripts e descoberta Pi)
npm test

# Exigir CLI pi e confirmar a descoberta das 18 skills via /skill:*
npm run test:pi

# Instalar/reconciliar no usuário (~/.pi/agent/settings.json)
./scripts/install.sh install

# Instalar/reconciliar no projeto atual (.pi/settings.json)
./scripts/install.sh install --local

# Atualizar/reconciliar source local e depois rodar /reload no Pi
./scripts/install.sh update

# Listar, remover ou experimentar sem instalar
./scripts/install.sh status
./scripts/install.sh remove --local
./scripts/install.sh try

# Equivalentes manuais
pi -e /home/allan.batista/Workspaces/allanbatista/my-pi-packages
pi install /home/allan.batista/Workspaces/allanbatista/my-pi-packages
```

`npm test` não executa modelos com escrita por padrão. Testes de scripts JEV/worktree usam `python3 -B`; os testes TypeScript de revisão são pulados sem `JEV_TYPESCRIPT_MODULE`.

## Coding Style & Naming Conventions

Escreva documentação e instruções em pt-BR. Use en-US apenas para chaves técnicas, nomes de arquivos, identificadores e campos exigidos por manifestos.

Use Markdown conciso em `SKILL.md`, com frontmatter YAML contendo pelo menos `name` e `description`. Nomeie skills e diretórios em kebab-case ASCII, sem prefixo.

## Testing Guidelines

Validação mínima para mudanças no pacote:

- `package.json` parseia, `name` é `my-pi-packages`, contém `keywords: ["pi-package"]` e `pi.skills: ["./skills"]`.
- Existem 18 skills com frontmatter `name`/`description`, nome igual ao diretório e `agents/openai.yaml` correspondente.
- Links relativos das skills e de `references/RUNTIME.md` resolvem no repositório.
- `./scripts/validate.sh` passa sem erro (sem efeitos colaterais fora do workspace).
- `scripts/install.sh` é executável, passa em `bash -n` e os testes de `test/install-script.test.js` cobrem `install`, `update`, `status`, `remove` e `try` nos escopos global e local.
- `npx skills-ref validate` passa em cada skill.
- `npm test` passa (estrutura, scripts JEV/worktree e descoberta RPC das skills no Pi).
- `npm run test:pi` confirma a descoberta real das 18 skills via `/skill:*` quando o CLI `pi` está disponível.
- O pacote mantém o padrão portado: manifestos `.codex-plugin`/`.claude-plugin` e `agents/openai.yaml` são esperados; resíduos do porte antigo (`batista-*`, `.memory/`, `agents/`, `extensions/`, `PI_ADAPTATION.md`, `WORKFLOW_COMMON.md`, `MODEL_POLICY.md`) não devem voltar.

## Agent-Specific Instructions

Antes de editar, leia este arquivo e preserve o menor diff seguro. Não gere scaffolding futuro sem necessidade. Se uma regra durável mudar, atualize este `AGENTS.md`.

A invocação `/skill:<nome>` é entrada do usuário, não chamada entre skills. As skills portadas coordenam pela ferramenta de colaboração descrita em `references/RUNTIME.md`; managers permanecem na sessão raiz e folhas recebem contexto mínimo.
