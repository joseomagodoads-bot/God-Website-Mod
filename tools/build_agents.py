#!/usr/bin/env python3
"""Gera os agentes do Claude Code e do Codex a partir dos papéis canônicos.

Fonte única: skills/god-website-mode/papeis/*.md (frontmatter simples + corpo).
Saídas:
  agents/<name>.md          subagentes do Claude Code (plugin ou ~/.claude/agents)
  codex/agents/<name>.toml  agentes personalizados do Codex (~/.codex/agents ou .codex/agents)

Uso: python3 tools/build_agents.py [--check]
  --check  não grava; falha se as saídas estiverem desatualizadas.
"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PAPEIS = RAIZ / "skills" / "god-website-mode" / "papeis"
SAIDA_CLAUDE = RAIZ / "agents"
SAIDA_CODEX = RAIZ / "codex" / "agents"
AVISO = "Gerado por tools/build_agents.py a partir de skills/god-website-mode/papeis/{arq}. Edite o original."


def ler_papel(p):
    texto = p.read_text(encoding="utf-8")
    if not texto.startswith("---\n"):
        raise SystemExit("%s: falta frontmatter" % p)
    fim = texto.index("\n---\n", 4)
    meta = {}
    for linha in texto[4:fim].splitlines():
        if linha.strip():
            k, v = linha.split(":", 1)
            meta[k.strip()] = v.strip()
    for campo in ("name", "description"):
        if not meta.get(campo):
            raise SystemExit("%s: frontmatter sem %s" % (p, campo))
    corpo = texto[fim + 5:].lstrip("\n")
    return meta, corpo


def yaml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def toml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def gerar_claude(meta, corpo, arq):
    linhas = ["---", "name: %s" % meta["name"], "description: %s" % yaml_str(meta["description"]), "model: inherit"]
    if meta.get("claude_disallowed_tools"):
        linhas.append("disallowedTools: %s" % meta["claude_disallowed_tools"])
    linhas.append("---")
    return "\n".join(linhas) + "\n\n<!-- %s -->\n\n%s" % (AVISO.format(arq=arq), corpo)


def gerar_codex(meta, corpo, arq):
    if "'''" in corpo:
        raise SystemExit("%s: o corpo não pode conter ''' (string literal TOML)" % arq)
    return ("# %s\n" % AVISO.format(arq=arq) +
            "name = %s\n" % toml_str(meta["name"]) +
            "description = %s\n" % toml_str(meta["description"]) +
            "developer_instructions = '''\n%s'''\n" % corpo)


def main():
    checar = "--check" in sys.argv
    saidas = {}
    papeis = sorted(PAPEIS.glob("*.md"))
    if not papeis:
        raise SystemExit("Nenhum papel em %s" % PAPEIS)
    for p in papeis:
        meta, corpo = ler_papel(p)
        saidas[SAIDA_CLAUDE / ("%s.md" % meta["name"])] = gerar_claude(meta, corpo, p.name)
        saidas[SAIDA_CODEX / ("%s.toml" % meta["name"])] = gerar_codex(meta, corpo, p.name)
    desatualizados = []
    for destino, conteudo in saidas.items():
        atual = destino.read_text(encoding="utf-8") if destino.exists() else None
        if atual != conteudo:
            desatualizados.append(destino)
            if not checar:
                destino.parent.mkdir(parents=True, exist_ok=True)
                destino.write_text(conteudo, encoding="utf-8")
    esperados = set(saidas)
    sobras = [x for pasta, ext in ((SAIDA_CLAUDE, "*.md"), (SAIDA_CODEX, "*.toml"))
              for x in pasta.glob(ext) if x not in esperados]
    if checar:
        if desatualizados or sobras:
            for d in desatualizados:
                print("DESATUALIZADO %s" % d.relative_to(RAIZ))
            for s in sobras:
                print("SEM ORIGEM    %s" % s.relative_to(RAIZ))
            return 1
        print("Agentes em sincronia com os papéis (%d papéis, %d arquivos)." % (len(papeis), len(saidas)))
        return 0
    for s in sobras:
        print("Aviso: %s não corresponde a nenhum papel (remova se for antigo)." % s.relative_to(RAIZ))
    print("Gerados: %s" % (", ".join(str(d.relative_to(RAIZ)) for d in desatualizados) or "nada mudou"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
