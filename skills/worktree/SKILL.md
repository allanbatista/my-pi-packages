---
name: worktree
description: Inspeciona ou executa operações solicitadas em Git worktrees, com helpers do projeto e isolamento de estado e portas. Use para preparar, verificar, migrar ou remover worktrees; SQLite somente quando o projeto já o suporta.
---

# Worktrees isolados

Leia `AGENTS.md` e confirme repositório, branch, operação autorizada, write set e ambiente de teste antes de mutar. `status` é somente leitura. Inicialização e migração exigem autorização para a operação; reset e remoção são destrutivos e precisam de autorização específica. Não faça merge, remoção ou limpeza automática ao terminar outra tarefa.

A criação local de branch ou worktree, inclusive da branch criada pelo helper, está sempre autorizada. Priorize o worktree conforme `references/RUNTIME.md`.

Resolva `WT_SH` para o caminho absoluto de `scripts/wt.sh` dentro desta skill. Execute operações locais na raiz do checkout selecionado, sem depender do cwd do plugin.

## Criação e remoção

O script delega exclusivamente a `mkworktree` e `rmworktree`, encontrados no PATH ou em `~/Apps/bin/`. Helper ausente é erro; não substitua por Git direto, `rm -rf` ou `--force` implícito.

```bash
WT_SH="<diretório absoluto desta skill>/scripts/wt.sh"
bash "$WT_SH" create <nova-branch> <branch-base> <repo>
bash "$WT_SH" remove <dir-do-worktree>
```

`mkworktree` define o destino e copia arquivos não versionados preservando symlinks. Confira o caminho retornado e os arquivos copiados antes de iniciar workers. O wrapper não inicializa banco nem muda o cwd automaticamente.

`rmworktree` pode remover também a branch local: confira trabalho pendente e autorização antes de chamar. Nunca acrescente `--yes` ou `--force` sem autorização. Falha do helper é propagada; o wrapper não limpa bancos nem diretórios por conta própria.

## Ambiente SQLite e portas

SQLite só é aplicável quando o projeto já oferece esse backend. Não altere provider, ORM ou configuração para substituir PostgreSQL/MySQL. Quando o fluxo depende do banco real, siga o isolamento de schema/banco/containers indicado pelo projeto; SQLite em memória não comprova o E2E de outro banco.

Antes de `init`, `.env.worktree` e `.tmp/dev.sqlite` devem estar ignorados pelo Git. Registre essa configuração no write set se precisar alterá-la. Um arquivo de ambiente existente é preservado, nunca sobrescrito.

```bash
bash "$WT_SH" init [slot]
bash "$WT_SH" status
```

`init` aceita slots decimais de 1 a 625; atribui porta `3000 + slot * 100`, confere slots do mesmo repositório e sockets TCP em escuta e serializa a alocação com `flock`. Requer Linux com `flock` e `ss`. O check não reserva a porta: confirme novamente ao iniciar a aplicação. Outros serviços, filas, buckets, schemas e portas continuam exigindo isolamento próprio.

O ambiente define banco relativo `.tmp/dev.sqlite`. O consumidor deve carregar esse arquivo como dados, usando o mecanismo já adotado pelo projeto; não execute `source` em arquivos recebidos. O helper de migração valida o formato exato gerado e exporta URLs absolutas sem executar conteúdo do arquivo.

## Migração e reset

Use o comando de migração existente e autorizado do projeto. Não há detecção heurística de ORM, instalação via `npx`, fallback para `db push` nem sucesso sem migração.

```bash
bash "$WT_SH" db migrate -- <comando> [args...]
# Somente com reset destrutivo autorizado:
bash "$WT_SH" db reset --yes
```

A migração propaga o exit code. Reset exige raiz Git, ambiente válido e paths locais sem symlink; remove apenas `dev.sqlite` e sidecars conhecidos, preservando backups e arquivos vizinhos. Confirme que nenhum processo está usando o banco antes do reset.

## Validação e resultado

Após mudança executável no helper, execute CLI real em repositório descartável: criar pelo helper, inicializar, migrar, inspecionar dados/porta/slot e remover somente o worktree de teste autorizado. Cubra helper ausente, argumentos com espaços, slots inválidos/ocupados, concorrência, ambiente existente/malicioso, symlinks, reset sem autorização e falha da migração.

Registre ambiente, comando, resultado esperado/observado, paths e blockers sem segredos. Só conclua a operação quando os artefatos finais comprovarem seu resultado; comandos de configuração não comprovam o comportamento da aplicação.
