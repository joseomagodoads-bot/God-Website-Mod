#!/usr/bin/env python3
"""Validação completa do pacote God Website Mode antes de publicar.

Uso: python3 tools/validar.py
Confere: catálogos (SHA-256 e contagens), agentes em sincronia com papeis/, TOML do Codex,
frontmatter da skill e dos agentes, manifestos do plugin, comandos `gwm` citados nos textos,
seções `gwm show` citadas, caracteres estranhos, capture.mjs e o teste de ponta a ponta.
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILL = RAIZ / "skills" / "god-website-mode"
GWM = SKILL / "scripts" / "gwm.py"
erros = []


def ok(cond, msg):
    print(("  ✓ " if cond else "  ✗ ") + msg)
    if not cond:
        erros.append(msg)


def rodar(*cmd, cwd=RAIZ):
    r = subprocess.run(list(cmd), cwd=cwd, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def frontmatter(texto):
    if not texto.startswith("---\n"):
        return None
    fim = texto.index("\n---\n", 4)
    meta = {}
    for linha in texto[4:fim].splitlines():
        if ":" in linha:
            k, v = linha.split(":", 1)
            meta[k.strip()] = v.strip().strip('"')
    return meta


def main():
    print("Catálogo")
    c, out = rodar(sys.executable, str(GWM), "verify")
    ok(c == 0, "gwm verify: " + out.strip().splitlines()[-1])

    print("Agentes")
    c, out = rodar(sys.executable, str(RAIZ / "tools" / "build_agents.py"), "--check")
    ok(c == 0, "agents/ e codex/agents/ em sincronia com papeis/")
    try:
        import tomllib
        for f in sorted((RAIZ / "codex" / "agents").glob("*.toml")):
            d = tomllib.loads(f.read_text(encoding="utf-8"))
            ok(all(d.get(k) for k in ("name", "description", "developer_instructions")) and d["name"] == f.stem,
               "Codex %s: name, description e developer_instructions válidos" % f.name)
    except ImportError:
        print("  · tomllib indisponível (Python < 3.11): TOML não verificado")
    for f in sorted((RAIZ / "agents").glob("*.md")):
        m = frontmatter(f.read_text(encoding="utf-8")) or {}
        ok(m.get("name") == f.stem and m.get("description") and m.get("model") == "inherit",
           "Claude Code %s: frontmatter válido" % f.name)

    print("Skill")
    texto = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    m = frontmatter(texto) or {}
    ok(m.get("name") == SKILL.name, "name da skill = nome da pasta (%s)" % SKILL.name)
    desc = m.get("description", "")
    ok(0 < len(desc) <= 1024 and "<" not in desc and ">" not in desc, "description com %d caracteres, sem < >" % len(desc))
    ok(len(texto.splitlines()) < 500, "SKILL.md com %d linhas (< 500)" % len(texto.splitlines()))
    ok((SKILL / "agents" / "openai.yaml").exists(), "agents/openai.yaml presente")
    yaml_txt = (SKILL / "agents" / "openai.yaml").read_text(encoding="utf-8")
    for rel in re.findall(r'icon_(?:small|large):\s*"\./([^"]+)"', yaml_txt):
        ok((SKILL / rel).exists(), "ícone do Codex existe: %s" % rel)

    print("Ícone e logo")
    icone = RAIZ / "assets" / "icon.png"
    if icone.exists():
        cab = icone.read_bytes()[:24]
        w, h = int.from_bytes(cab[16:20], "big"), int.from_bytes(cab[20:24], "big")
        tam = icone.stat().st_size
        ok(cab.startswith(b"\x89PNG") and w == h and 512 <= w <= 2048 and tam < 2 * 1024 * 1024,
           "assets/icon.png: PNG quadrado de %dx%d px, %d KB (exigência: 512–2048 px, < 2 MB)" % (w, h, tam // 1024))
    else:
        ok(False, "assets/icon.png ausente")

    print("Plugin Claude Code")
    for nome in ("plugin.json", "marketplace.json"):
        try:
            json.loads((RAIZ / ".claude-plugin" / nome).read_text(encoding="utf-8"))
            ok(True, ".claude-plugin/%s é JSON válido" % nome)
        except Exception as e:
            ok(False, ".claude-plugin/%s: %s" % (nome, e))
    plugin = json.loads((RAIZ / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    for a in plugin.get("agents", []):
        ok((RAIZ / a).exists(), "agente declarado no plugin existe: %s" % a)
    if shutil.which("claude"):
        c, out = rodar("claude", "plugin", "validate", ".")
        ok(c == 0, "claude plugin validate .")
    else:
        print("  · claude CLI ausente: rode `claude plugin validate .` manualmente")

    print("Referências cruzadas nos textos")
    c, ajuda = rodar(sys.executable, str(GWM), "--help")
    subcomandos = set(re.findall(r"\{([^}]+)\}", ajuda)[0].split(",")) if "{" in ajuda else set()
    textos = [SKILL / "SKILL.md"] + sorted((SKILL / "papeis").glob("*.md")) + [RAIZ / "README.md"]
    citados, alvos = set(), set()
    for t in textos:
        conteudo = t.read_text(encoding="utf-8")
        for sub in re.findall(r"`gwm (\w[\w-]*)", conteudo):
            citados.add(sub)
        for alvo in re.findall(r"`gwm show ([\w-]+)`", conteudo):
            alvos.add(alvo)
        estranhos = re.findall(r"[Ѐ-ӿͰ-Ͽ​-‏﻿]", conteudo)
        ok(not estranhos, "%s sem caracteres cirílicos/gregos/invisíveis" % t.relative_to(RAIZ))
    faltam = sorted(x for x in citados if x not in subcomandos)
    ok(not faltam, "subcomandos citados existem no gwm.py (%d citados)%s" % (
        len(citados), (": faltam " + ", ".join(faltam)) if faltam else ""))
    alvos_invalidos = []
    for a in sorted(alvos):
        if re.fullmatch(r"[A-Z]{3}|[A-Z]{3}-\d{3}|<.*>", a):
            continue
        c, _ = rodar(sys.executable, str(GWM), "show", a)
        if c != 0:
            alvos_invalidos.append(a)
    ok(not alvos_invalidos, "alvos de `gwm show` citados existem (%d)%s" % (
        len(alvos), (": inválidos " + ", ".join(alvos_invalidos)) if alvos_invalidos else ""))

    print("Scripts")
    if shutil.which("node"):
        c, out = rodar("node", str(SKILL / "scripts" / "capture.mjs"), "--help")
        ok(c == 0 and "--viewports" in out, "capture.mjs --help")
        for script in ("teste_brand.mjs", "teste_capture.mjs"):
            args = ["node", str(RAIZ / "tools" / script)]
            if script == "teste_capture.mjs":
                args.append("--sem-navegador")
            c, out = rodar(*args)
            ok(c == 0, script + " (sem navegador)" + ("" if c == 0 else "\n" + out[-2000:]))
    else:
        print("  · node ausente: capture.mjs não verificado")
    c, out = rodar("bash", "-n", str(RAIZ / "install.sh"))
    ok(c == 0, "install.sh sem erro de sintaxe")
    c, out = rodar(sys.executable, str(RAIZ / "tools" / "teste_gwm.py"))
    ok(c == 0, "teste de ponta a ponta do gwm.py" + ("" if c == 0 else "\n" + out[-2000:]))

    c, out = rodar(sys.executable, str(RAIZ / "tools" / "teste_lean.py"))
    ok(c == 0, "perfil enxuto e compatibilidade" + ("" if c == 0 else "\n" + out[-3000:]))

    print()
    if erros:
        print("%d problema(s)." % len(erros))
        return 1
    print("Pacote válido.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
