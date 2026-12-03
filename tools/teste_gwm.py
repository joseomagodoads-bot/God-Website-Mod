#!/usr/bin/env python3
"""Teste de ponta a ponta do scripts/gwm.py.

Simula um projeto que percorre as fases 01 a 06 até `check --final` e confirma que
cada regra do contrato bloqueia quando deve. Não usa rede nem navegador. As evidências artificiais abaixo testam apenas o schema;
não representam verificação de um website nem devem ser copiadas para projetos.
Uso: python3 tools/teste_gwm.py
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
GWM = RAIZ / "skills" / "god-website-mode" / "scripts" / "gwm.py"
falhas = []


def rodar(proj, *args, espera=0):
    r = subprocess.run([sys.executable, str(GWM)] + list(args), cwd=proj, capture_output=True, text=True)
    ok = (r.returncode == 0) if espera == 0 else (r.returncode != 0)
    if not ok:
        falhas.append("gwm %s → código %d (esperado %s)\n%s%s" % (
            " ".join(args), r.returncode, "0" if espera == 0 else "≠0", r.stdout[-1500:], r.stderr[-1500:]))
    return r.stdout + r.stderr


def afirmar(cond, msg):
    if not cond:
        falhas.append(msg)


def ler(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def gravar(p, d):
    Path(p).write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")


def decidir(proj, familias=None, ids=None, status="decided", depende=None):
    for arq in sorted((proj / ".gwm" / "decisoes").glob("*.json")):
        dados = ler(arq)
        for e in dados["decisoes"]:
            if familias and dados["familia"] not in familias and not (ids and e["catalog_id"] in ids):
                continue
            if not familias and ids and e["catalog_id"] not in ids:
                continue
            if e["status"] != "pending":
                continue
            e.update({
                "applies": True, "status": status, "origin": "project_decision", "revision": 1,
                "value": {"type": "string", "data": "valor concreto de teste para %s" % e["catalog_id"], "unit": None},
                "scope": {"pages": ["/"], "components": [], "viewport_ranges": [], "states": []},
                "decision_note": "decisão de teste", "acceptance": ["condição observável de teste"],
                "depends_on": depende or [], "evidence": [], "verified_against": {"self_revision": None, "dependencies": []},
            })
        gravar(arq, dados)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        proj = Path(tmp)
        g = proj / ".gwm"
        rodar(proj, "verify")
        rodar(proj, "init", "--perfil", "completo")
        afirmar(len(ler(g / "decisoes" / "TIP.json")["decisoes"]) == 42, "TIP deveria ter 42 IDs")
        saida = rodar(proj, "init")
        afirmar("nada" in saida, "init repetido não deveria sobrescrever")

        # Fase 01
        rodar(proj, "check", "--fase", "01", espera=1)
        p = ler(g / "projeto.json")
        p["ambiente"]["runtime"] = "teste"
        p["contexto"].update({"pedido": "site de teste", "publico": "arquitetos", "acao_principal": "pedir orçamento",
                              "escopo": {"paginas": ["/"], "fora_do_escopo": []},
                              "lacunas": [{"descricao": "fotos", "classe": "hipotese_reversivel", "tratamento": "demo identificada"}]})
        gravar(g / "projeto.json", p)
        rodar(proj, "check", "--fase", "01", espera=1)  # CON de contexto ainda pending
        decidir(proj, ids=["CON-%03d" % n for n in list(range(1, 11)) + list(range(19, 24))])
        rodar(proj, "fase", "01", "passed")

        # Fase 02
        rodar(proj, "check", "--fase", "02", espera=1)
        p = ler(g / "projeto.json")
        for k in p["variaveis"]:
            p["variaveis"][k] = {"value": "valor de %s" % k, "revision": 1, "consequencia": "efeito"}
        h = {"protagonista": "obra", "silhueta": "palco", "organizacao_leitura": "índice", "tratamento_midia": "documental",
             "gesto_identidade": "corte"}
        p["hipoteses"] = [dict(h, id="H1"), dict(h, id="H2", silhueta="campo editorial")]
        p["conceito"] = {"escolhido": "H1", "criterios": ["adequação"], "justificativa": "ganha em X", "descartes": []}
        gravar(g / "projeto.json", p)
        decidir(proj, familias=["CON", "ART", "NAR"])
        rodar(proj, "fase", "02", "passed")

        # Dependência e revisão
        con = ler(g / "decisoes" / "CON.json")
        con["decisoes"][10]["depends_on"] = [{"decision_id": "site.visual_thesis", "revision": 1}]
        gravar(g / "decisoes" / "CON.json", con)
        rodar(proj, "check")
        out = rodar(proj, "revisar", "site.visual_thesis", "--motivo", "teste de revisão")
        afirmar("CON-011" in out, "impacto deveria listar CON-011 como consumidor de site.visual_thesis")
        rodar(proj, "check", espera=1)  # dependência desatualizada
        con = ler(g / "decisoes" / "CON.json")
        con["decisoes"][10]["depends_on"] = [{"decision_id": "site.visual_thesis", "revision": 2}]
        gravar(g / "decisoes" / "CON.json", con)
        rodar(proj, "check")

        # Fase 03
        decidir(proj, familias=["TIP", "COR", "SUP"])
        rodar(proj, "na", "CTL-031", "CTL-032", "--motivo", "sem oferta comercial")
        rodar(proj, "na", "CTL-033", espera=1)  # sem --motivo
        decidir(proj, familias=["CTL"])
        rodar(proj, "check", "--fase", "03", espera=1)  # sem evidência da amostra
        (g / "evidencias" / "fase03").mkdir(parents=True)
        (g / "evidencias" / "fase03" / "amostra.png").write_bytes(b"\x89PNG\r\n\x1a\n" + b"\0" * 40)
        rodar(proj, "fase", "03", "passed", "--evidencia", ".gwm/evidencias/fase03/amostra.png")

        # Fase 04
        decidir(proj, familias=["COM", "CPY", "DEM", "MID", "CMP", "RSP"])
        campos = ["question", "contribution", "protagonist", "content", "layout", "density", "surface", "typography",
                  "media", "interaction", "responsive", "previous_relation", "next_relation", "acceptance"]
        secoes = [dict({c: "conteúdo %s" % c for c in campos}, id="home.%d" % i) for i in range(3)]
        sec = {"paginas": [{"rota": "/", "secoes": secoes}],
               "mapa_de_ritmo": [{"secao": "home.%d" % i, "protagonista": "x", "eixo_alinhamento": "e", "fundo": "f",
                                  "densidade": "d", "escala_dominante": "s", "proporcao_midia": "1:1", "interacao": "nenhuma",
                                  "silhueta": "mesma"} for i in range(3)]}
        sec["paginas"][0]["secoes"][1]["content"] = "lorem ipsum dolor"
        gravar(g / "secoes.json", sec)
        out = rodar(proj, "check", "--fase", "04", espera=1)
        afirmar("marcador provisório" in out, "deveria acusar lorem ipsum na ficha")
        afirmar("mesma silhueta" in out, "deveria avisar três silhuetas iguais seguidas")
        sec["paginas"][0]["secoes"][1]["content"] = "texto final da seção"
        gravar(g / "secoes.json", sec)
        rodar(proj, "fase", "04", "passed")

        # Fase 05
        decidir(proj, familias=["ENG", "MOT", "ORQ"])
        rodar(proj, "check", "--fase", "05", espera=1)  # nada implementado, sem build
        (proj / "dist").mkdir()
        (proj / "dist" / "index.html").write_text("<!doctype html><html lang='pt-BR'><body><h1>Ateliê</h1></body></html>",
                                                 encoding="utf-8")
        (g / "evidencias" / "build.log").write_text("build ok", encoding="utf-8")
        p = ler(g / "projeto.json")
        p["execucao"].update({"comando_build": "true", "pasta_publica": "dist",
                              "ultimo_build": {"ok": True, "data": "hoje", "evidencia": ".gwm/evidencias/build.log"}})
        gravar(g / "projeto.json", p)
        rodar(proj, "status", "TIP-001", "implemented", "--evidencia", "dist/index.html:1")
        rodar(proj, "status", "TIP-002", "verified", "--evidencia", "dist/index.html", espera=1)  # sem --metodo
        for arq in (g / "decisoes").glob("*.json"):
            dados = ler(arq)
            for e in dados["decisoes"]:
                if e.get("applies") is True and e["status"] == "decided" and dados["familia"] != "VAL":
                    e["status"] = "implemented"
                    e["evidence"] = ["dist/index.html"]
            gravar(arq, dados)
        rodar(proj, "fase", "05", "passed")

        # Fase 06
        decidir(proj, familias=["VAL"])
        rodar(proj, "status", "TIP-001", "verified", "--evidencia", ".gwm/evidencias/fase03/amostra.png", "--metodo", "inspection")
        for arq in (g / "decisoes").glob("*.json"):
            dados = ler(arq)
            for e in dados["decisoes"]:
                if e.get("applies") is True and e["status"] in ("implemented", "decided"):
                    e["status"] = "verified"
                    e["evidence"] = [".gwm/evidencias/fase03/amostra.png"]
                    deps = [{"decision_id": d["decision_id"], "revision": d["revision"]} for d in e.get("depends_on", [])]
                    e["verified_against"] = {"self_revision": e["revision"], "dependencies": deps}
            gravar(arq, dados)
        for gt in ler(g / "gates.json")["gates"]:
            rodar(proj, "gate", gt["id"], "passed", "--evidencia", ".gwm/evidencias/fase03/amostra.png", "--metodo", "inspection")
        rodar(proj, "gate", "G12", "not_applicable", espera=1)  # sem --obs
        issue = {"element": "home.hero", "context": {"route": "/", "viewport": "390x844", "state": "carregado"},
                 "expected": "x", "observed": "y", "impact": "z", "owner": "Especialista em tipografia",
                 "parameter_ids": ["TIP-016"], "correction": "c", "recheck": "r", "gravidade": "maior"}
        rodar(proj, "issue", "nova", "--dados", json.dumps(issue))
        rodar(proj, "issue", "nova", "--dados", json.dumps(dict(issue, gravidade="grave")), espera=1)
        rodar(proj, "check", "--final", espera=1)  # issue aberta e sem ENTREGA.md
        rodar(proj, "issue", "status", "I-001", "corrigida", espera=1)  # sem evidência
        rodar(proj, "issue", "status", "I-001", "corrigida", "--evidencia", "dist/index.html")
        rodar(proj, "issue", "status", "I-001", "verificada", "--evidencia", ".gwm/evidencias/fase03/amostra.png")
        modelo = (RAIZ / "skills" / "god-website-mode" / "templates" / "ENTREGA.md").read_text(encoding="utf-8")
        (g / "ENTREGA.md").write_text(modelo, encoding="utf-8")
        out = rodar(proj, "check", "--final", espera=1)
        afirmar("campos do modelo" in out, "ENTREGA.md copiado do modelo deveria ser recusado")
        preenchido = modelo.replace("<nome do projeto>", "Ateliê").replace("r<n>", "r9").replace("<AAAA-MM-DD>", "2026-12-01")
        import re
        preenchido = re.sub(r"^(\| G\d\d · [^|]+\|)\s*\|\s*\|\s*\|", r"\1 passed | captura | inspection |", preenchido, flags=re.M)
        (g / "ENTREGA.md").write_text(preenchido, encoding="utf-8")
        rodar(proj, "fase", "06", "passed")
        rodar(proj, "check", "--final")

        # Conteúdo público com texto provisório e termo interno
        (proj / "dist" / "sobre.html").write_text("<p>Lorem ipsum</p><!-- TIP-016 --><p>gwm-construtor</p>", encoding="utf-8")
        out = rodar(proj, "check", "--final", espera=1)
        afirmar("texto provisório" in out and "termo interno" in out, "scan deveria bloquear o conteúdo público")
        rodar(proj, "scan", "dist", espera=1)
        (proj / "dist" / "sobre.html").unlink()
        rodar(proj, "check", "--final")
        rodar(proj, "painel")
        rodar(proj, "contraste", "#767676", "#ffffff")
        rodar(proj, "show", "nucleo")
        rodar(proj, "show", "inexistente", espera=1)

    if falhas:
        print("FALHAS (%d):" % len(falhas))
        for f in falhas:
            print("-", f)
        return 1
    print("teste_gwm: todas as verificações passaram.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
