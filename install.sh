#!/usr/bin/env bash
# Instala o God Website Mode (skill + 5 papéis, especialistas acionados sob demanda) no Claude Code e/ou no Codex.
#
#   ./install.sh                      Claude Code e Codex, escopo do usuário
#   ./install.sh --claude             só Claude Code
#   ./install.sh --codex              só Codex
#   ./install.sh --projeto ~/meu-site instala dentro de um projeto (versionável com o repositório)
#   ./install.sh --link               usa links simbólicos (para quem edita a skill)
#   ./install.sh --desinstalar        remove o que este script instala
#
# Destinos
#   Claude Code  usuário: ~/.claude/skills/god-website-mode   ~/.claude/agents/gwm-*.md
#                projeto: <p>/.claude/skills/god-website-mode  <p>/.claude/agents/gwm-*.md
#   Codex        usuário: ~/.agents/skills/god-website-mode   ${CODEX_HOME:-~/.codex}/agents/gwm-*.toml
#                (versões antigas do Codex: CODEX_SKILLS_DIR=~/.codex/skills ./install.sh --codex)
#                projeto: <p>/.agents/skills/god-website-mode  <p>/.codex/agents/gwm-*.toml
set -euo pipefail

ORIGEM="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_ORIGEM="$ORIGEM/skills/god-website-mode"
NOME="god-website-mode"
CLAUDE=0; CODEX=0; PROJETO=""; LINK=0; DESINSTALAR=0

ajuda() { sed -n '2,16p' "$0" | sed 's/^# \{0,1\}//'; }

while [ $# -gt 0 ]; do
  case "$1" in
    --claude) CLAUDE=1 ;;
    --codex) CODEX=1 ;;
    --projeto|--project) shift; PROJETO="${1:?informe a pasta do projeto}" ;;
    --link) LINK=1 ;;
    --desinstalar|--uninstall) DESINSTALAR=1 ;;
    -h|--help) ajuda; exit 0 ;;
    *) echo "Opção desconhecida: $1" >&2; ajuda; exit 2 ;;
  esac
  shift
done
if [ "$CLAUDE" = 0 ] && [ "$CODEX" = 0 ]; then CLAUDE=1; CODEX=1; fi
[ -f "$SKILL_ORIGEM/SKILL.md" ] || { echo "Rode este script de dentro do repositório god-website-mode." >&2; exit 1; }

if [ -n "$PROJETO" ]; then
  mkdir -p "$PROJETO"
  BASE="$(cd "$PROJETO" && pwd)"
  CLAUDE_SKILLS="$BASE/.claude/skills"; CLAUDE_AGENTS="$BASE/.claude/agents"
  CODEX_SKILLS="$BASE/.agents/skills";  CODEX_AGENTS="$BASE/.codex/agents"
else
  CLAUDE_SKILLS="$HOME/.claude/skills"; CLAUDE_AGENTS="$HOME/.claude/agents"
  CODEX_SKILLS="${CODEX_SKILLS_DIR:-$HOME/.agents/skills}";  CODEX_AGENTS="${CODEX_HOME:-$HOME/.codex}/agents"
fi

colocar() { # origem destino
  local de="$1" para="$2"
  mkdir -p "$(dirname "$para")"
  if [ -L "$para" ] || [ -e "$para" ]; then rm -rf "$para"; fi
  if [ "$LINK" = 1 ]; then ln -s "$de" "$para"; else cp -R "$de" "$para"; fi
  echo "  ✓ $para"
}

remover() {
  if [ -L "$1" ] || [ -e "$1" ]; then rm -rf "$1"; echo "  ✗ $1"; fi
}

if [ "$DESINSTALAR" = 1 ]; then
  echo "Removendo God Website Mode…"
  if [ "$CLAUDE" = 1 ]; then
    remover "$CLAUDE_SKILLS/$NOME"
    for a in gwm-diretor-criativo gwm-construtor gwm-revisor gwm-conteudo-midia gwm-sistema-visual; do remover "$CLAUDE_AGENTS/$a.md"; done
  fi
  if [ "$CODEX" = 1 ]; then
    remover "$CODEX_SKILLS/$NOME"
    for a in gwm-diretor-criativo gwm-construtor gwm-revisor gwm-conteudo-midia gwm-sistema-visual; do remover "$CODEX_AGENTS/$a.toml"; done
  fi
  exit 0
fi

if command -v python3 >/dev/null 2>&1; then
  python3 "$ORIGEM/tools/build_agents.py" --check >/dev/null || {
    echo "Os agentes gerados estão desatualizados em relação a papeis/. Rode: python3 tools/build_agents.py" >&2; exit 1; }
  python3 "$SKILL_ORIGEM/scripts/gwm.py" verify >/dev/null || {
    echo "Os catálogos em references/ não conferem com CHECKSUMS.sha256. Instalação interrompida." >&2; exit 1; }
else
  echo "Aviso: python3 não encontrado. A skill depende de python3 para o scripts/gwm.py." >&2
fi

if [ "$CLAUDE" = 1 ]; then
  echo "Claude Code:"
  colocar "$SKILL_ORIGEM" "$CLAUDE_SKILLS/$NOME"
  for a in "$ORIGEM"/agents/gwm-*.md; do colocar "$a" "$CLAUDE_AGENTS/$(basename "$a")"; done
fi
if [ "$CODEX" = 1 ]; then
  echo "Codex:"
  colocar "$SKILL_ORIGEM" "$CODEX_SKILLS/$NOME"
  for a in "$ORIGEM"/codex/agents/gwm-*.toml; do colocar "$a" "$CODEX_AGENTS/$(basename "$a")"; done
fi

cat <<EOF

Pronto. Reinicie o Claude Code ou o Codex para carregar a skill e os agentes.
  Claude Code: /god-website-mode  (ou peça: "use god-website-mode para criar ...")
  Codex:       \$god-website-mode  (ou /skills)
Requisitos: python3 (obrigatório). Node + Playwright (opcional, para scripts/capture.mjs).
EOF
