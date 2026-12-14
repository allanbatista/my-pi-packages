#!/usr/bin/env bash
set -euo pipefail

DEFAULT_PORT_BASE=3000

fail() { echo "Erro: $*" >&2; return 1; }

usage() {
  cat <<'EOF'
Uso do wt.sh:
  init [slot]                          Inicializa ambiente SQLite ignorado pelo Git
  create <nova-branch> <branch-base> <repo>  Delega exclusivamente a mkworktree
  remove [--yes] [--force] <dir>        Delega exclusivamente a rmworktree
  status                               Inspeciona worktrees e ambiente local
  db reset --yes                       Remove apenas dev.sqlite e seus sidecars
  db migrate -- <comando> [args...]     Executa a migração explícita, sem fallback
EOF
}

require_root() {
  ROOT_DIR=$(git rev-parse --show-toplevel) || return 1
  ROOT_DIR=$(cd "$ROOT_DIR" && pwd -P)
  [[ "$(pwd -P)" == "$ROOT_DIR" ]] || fail "Execute na raiz do repositório/worktree."
}

resolve_helper() {
  local helper
  if helper=$(command -v "$1"); then
    printf '%s\n' "$helper"
  elif [[ -x "${HOME:?}/Apps/bin/$1" ]]; then
    printf '%s\n' "$HOME/Apps/bin/$1"
  else
    fail "Helper $1 indisponível; nenhum fallback será executado."
  fi
}

validate_slot() {
  [[ "$1" =~ ^[1-9][0-9]{0,2}$ ]] && (( $1 <= 625 )) || fail "Slot deve ser decimal entre 1 e 625."
}

write_env() {
  local slot="$1"
  cat <<EOF
# Gerado automaticamente por wt.sh
WORKTREE_SLOT=$slot
PORT_OFFSET=$((slot * 100))
PORT=$((DEFAULT_PORT_BASE + slot * 100))
DB_DRIVER=sqlite
DB_FILE=.tmp/dev.sqlite
DATABASE_URL="file:./.tmp/dev.sqlite"
SQLITE_URL="sqlite:///./.tmp/dev.sqlite"
EOF
}

load_env() {
  require_root
  [[ -f .env.worktree && ! -L .env.worktree ]] || fail "Ambiente .env.worktree ausente ou symlink."
  local slot
  slot=$(sed -n 's/^WORKTREE_SLOT=//p' .env.worktree)
  validate_slot "$slot"
  cmp -s .env.worktree <(write_env "$slot") || fail "Ambiente divergente; não será executado como shell."
  [[ -d .tmp && ! -L .tmp ]] || fail "Diretório .tmp ausente ou symlink."
  local suffix
  for suffix in '' -wal -shm -journal; do
    [[ ! -L ".tmp/dev.sqlite$suffix" ]] || fail "Banco/sidecar não pode ser symlink."
  done
  export WORKTREE_SLOT="$slot" PORT_OFFSET=$((slot * 100)) PORT=$((DEFAULT_PORT_BASE + slot * 100))
  export DB_DRIVER=sqlite DB_FILE="$ROOT_DIR/.tmp/dev.sqlite"
  export DATABASE_URL="file:$DB_FILE" SQLITE_URL="sqlite:///$DB_FILE"
}

snapshot_worktrees() {
  WORKTREE_SNAPSHOT=$(mktemp)
  trap 'rm -f -- "$WORKTREE_SNAPSHOT"' EXIT
  git worktree list --porcelain -z > "$WORKTREE_SNAPSHOT"
}

slot_available() {
  local candidate="$1" entry wt_path slot listeners
  while IFS= read -r -d '' entry; do
    [[ "$entry" == 'worktree '* ]] || continue
    wt_path="${entry#worktree }"
    if [[ -f "$wt_path/.env.worktree" ]]; then
      slot=$(sed -n 's/^WORKTREE_SLOT=//p' "$wt_path/.env.worktree")
      [[ "$slot" != "$candidate" ]] || return 1
    fi
  done < "$WORKTREE_SNAPSHOT"
  listeners=$(ss -H -ltn "sport = :$((DEFAULT_PORT_BASE + candidate * 100))") || return 1
  [[ -z "$listeners" ]]
}

cmd_init() {
  [[ $# -le 1 ]] || fail "Uso: init [slot]."
  require_root
  command -v flock >/dev/null || fail "flock indisponível."
  command -v ss >/dev/null || fail "ss indisponível para conferir a porta."
  [[ ! -e .env.worktree && ! -L .env.worktree ]] || fail "Ambiente existente será preservado."
  [[ ! -L .tmp && ( ! -e .tmp || -d .tmp ) ]] || fail ".tmp deve ser um diretório local."
  git check-ignore -q .env.worktree || fail ".env.worktree deve estar ignorado pelo Git."
  git check-ignore -q .tmp/dev.sqlite || fail ".tmp/dev.sqlite deve estar ignorado pelo Git."
  local common lock_fd slot="${1:-}" candidate temporary
  common=$(git rev-parse --git-common-dir)
  exec {lock_fd}>"$common/wt-slot.lock"
  flock -x "$lock_fd"
  snapshot_worktrees
  [[ ! -e .env.worktree && ! -L .env.worktree ]] || fail "Ambiente existente será preservado."
  if [[ -n "$slot" ]]; then
    validate_slot "$slot"
    slot_available "$slot" || fail "Slot ou porta já utilizado."
  else
    for ((candidate=1; candidate<=625; candidate++)); do
      if slot_available "$candidate"; then slot="$candidate"; break; fi
    done
    [[ -n "$slot" ]] || fail "Nenhum slot/porta disponível."
  fi
  mkdir -p .tmp
  temporary=$(mktemp .env.worktree.XXXXXX)
  write_env "$slot" > "$temporary"
  chmod 600 "$temporary"
  mv -- "$temporary" .env.worktree
  flock -u "$lock_fd"
  exec {lock_fd}>&-
  echo "[wt.sh] Ambiente SQLite inicializado: slot $slot, porta $((DEFAULT_PORT_BASE + slot * 100))."
}

cmd_create() {
  [[ $# -eq 3 ]] || fail "Uso: create <nova-branch> <branch-base> <repo>."
  local helper
  helper=$(resolve_helper mkworktree) || return 1
  "$helper" "$1" "$2" "$3"
}

cmd_remove() {
  [[ $# -ge 1 ]] || fail "Uso: remove [--yes] [--force] <dir>."
  local helper
  helper=$(resolve_helper rmworktree) || return 1
  "$helper" "$@"
}

cmd_status() {
  [[ $# -eq 0 ]] || fail "Uso: status."
  require_root
  snapshot_worktrees
  local entry wt_dir branch slot port db_status
  printf '%-35s %-20s %-8s %-8s %s\n' DIRETÓRIO BRANCH SLOT PORTA SQLITE
  while IFS= read -r -d '' entry; do
    [[ "$entry" == 'worktree '* ]] || continue
    wt_dir="${entry#worktree }"
    branch=$(git -C "$wt_dir" symbolic-ref --short -q HEAD || git -C "$wt_dir" rev-parse --short HEAD)
    slot=-; port=-; db_status='não configurado'
    if [[ -f "$wt_dir/.env.worktree" ]]; then
      slot=$(sed -n 's/^WORKTREE_SLOT=//p' "$wt_dir/.env.worktree")
      port=$(sed -n 's/^PORT=//p' "$wt_dir/.env.worktree")
      db_status='pronto (vazio)'
      [[ ! -f "$wt_dir/.tmp/dev.sqlite" ]] || db_status='existe'
    fi
    printf '%-35s %-20s %-8s %-8s %s\n' "$(basename "$wt_dir")" "$branch" "$slot" "$port" "$db_status"
  done < "$WORKTREE_SNAPSHOT"
}

cmd_db_reset() {
  [[ $# -eq 1 && "$1" == --yes ]] || fail "Reset destrutivo exige: db reset --yes."
  load_env
  rm -f -- "$DB_FILE" "$DB_FILE-wal" "$DB_FILE-shm" "$DB_FILE-journal"
  echo "[wt.sh] Banco temporário e sidecars removidos; backups preservados."
}

cmd_db_migrate() {
  [[ $# -ge 2 && "$1" == -- ]] || fail "Uso: db migrate -- <comando> [args...]."
  shift
  load_env
  "$@"
}

ACTION="${1:-help}"
[[ $# -eq 0 ]] || shift
case "$ACTION" in
  init) cmd_init "$@" ;;
  create) cmd_create "$@" ;;
  remove|rm) cmd_remove "$@" ;;
  status) cmd_status "$@" ;;
  db)
    SUBACTION="${1:-}"
    [[ $# -eq 0 ]] || shift
    case "$SUBACTION" in
      reset) cmd_db_reset "$@" ;;
      migrate) cmd_db_migrate "$@" ;;
      *) fail "Subcomando db inválido: $SUBACTION." ;;
    esac
    ;;
  help|-h|--help) [[ $# -eq 0 ]] || fail "Help não aceita argumentos extras."; usage ;;
  *) fail "Comando desconhecido: $ACTION." ;;
esac
