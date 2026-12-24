#!/usr/bin/env bash
# Instala os agents e skills do kit no nível do USUÁRIO (valem para todos os projetos).
# Uso: bash scripts/instalar.sh            -> instala em ~/.claude
#      bash scripts/instalar.sh ./projeto  -> instala só no projeto (./projeto/.claude)
set -euo pipefail
KIT="$(cd "$(dirname "$0")/.." && pwd)"
DESTINO="${1:-$HOME}/.claude"
[ "${1:-}" != "" ] && DESTINO="$(cd "$1" && pwd)/.claude"

mkdir -p "$DESTINO/agents" "$DESTINO/skills"
for f in "$KIT"/agents/*.md; do
  n="$(basename "$f")"
  if [ -e "$DESTINO/agents/$n" ]; then echo "  [mantido] agents/$n já existe"; else cp "$f" "$DESTINO/agents/"; echo "  [ok] agents/$n"; fi
done
for d in "$KIT"/skills/*/; do
  n="$(basename "$d")"
  if [ -e "$DESTINO/skills/$n" ]; then echo "  [mantido] skills/$n já existe"; else cp -R "$d" "$DESTINO/skills/$n"; echo "  [ok] skills/$n"; fi
done
if [ "${1:-}" = "" ] && [ ! -e "$HOME/.claude/CLAUDE.md" ]; then
  cp "$KIT/templates/usuario-global/CLAUDE.md" "$HOME/.claude/CLAUDE.md"
  echo "  [ok] ~/.claude/CLAUDE.md criado a partir do template (personalize!)"
fi
echo
echo "Pronto. Abra o Claude Code e rode /agents para conferir."
echo "Obs.: o hook de proteção só é ativado ao instalar como PLUGIN (veja README)."
