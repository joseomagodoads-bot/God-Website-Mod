#!/usr/bin/env python3
"""Regression tests for the adaptive workflow (schema/CLI, not browser evidence)."""
import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("gwm", ROOT / "skills/god-website-mode/scripts/gwm.py")
gwm = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(gwm)


class LeanWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.g = self.root / ".gwm"

    def tearDown(self):
        self.tmp.cleanup()

    def cli(self, *args, ok=True):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            try:
                code = gwm.main(["--raiz", str(self.root), *args])
            except SystemExit as exc:
                code = exc.code if isinstance(exc.code, int) else 1
                out.write(str(exc.code))
        if ok:
            self.assertEqual(code, 0, out.getvalue())
        else:
            self.assertNotEqual(code, 0, out.getvalue())
        return out.getvalue()

    def read(self, rel):
        return json.loads((self.g / rel).read_text())

    def write(self, rel, data):
        (self.g / rel).write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    def ready_fixture(self):
        """A synthetic valid contract; the report is explicitly not a real browser test."""
        self.cli("init")
        for fam in gwm.FAMILIAS:
            self.cli("triagem", fam, "--motivo", "Contrato e artefatos cobrem esta família; sem decisão isolada neste fixture.")
        self.cli("triagem", "TIP", "--ids", "TIP-006", "--motivo", "Verificar fonte de reserva por risco específico.")
        sample = self.g / "evidencias/report.txt"
        sample.write_text("Fixture sintético de validação de esquema; não representa teste de navegador.")
        public = self.root / "dist"
        public.mkdir()
        (public / "index.html").write_text("<p>Entrega de café todo mês.</p>")
        p = self.read("projeto.json")
        p["ambiente"]["runtime"] = "fixture"
        p["contexto"].update(pedido="Loja de café", publico="Leitores", acao_principal="Ver produtos")
        p["contexto"]["escopo"]["paginas"] = ["/"]
        for variable in p["variaveis"]:
            p["variaveis"][variable] = {"value": "Escolha sintética", "revision": 1, "consequencia": "Contrato de teste"}
        p["hipoteses"] = [{key: "palco" for key in gwm.CAMPOS_HIPOTESE},
                           {key: "editorial" for key in gwm.CAMPOS_HIPOTESE}]
        p["conceito"] = {"escolhido": "palco", "criterios": ["tarefa"], "justificativa": "Escolha do fixture"}
        p["fases"]["03"]["evidencia"] = [".gwm/evidencias/report.txt"]
        p["execucao"].update(comando_build="fixture", pasta_publica="dist",
                            ultimo_build={"ok": True, "evidencia": ".gwm/evidencias/report.txt"})
        self.write("projeto.json", p)
        section = {key: "Conteúdo do fixture" for key in gwm.CAMPOS_SECAO}
        section["id"] = "home.catalogo"
        rhythm = {key: "Ritmo do fixture" for key in gwm.CAMPOS_RITMO}
        rhythm["secao"] = section["id"]
        self.write("secoes.json", {"paginas": [{"rota": "/", "secoes": [section]}], "mapa_de_ritmo": [rhythm]})
        tip = self.read("decisoes/TIP.json")
        tip["decisoes"][0].update(applies=True, status="implemented", origin="project_decision", revision=1,
                                  value="Arial, sans-serif", scope={"pages": ["/"]}, acceptance=["Texto legível sem fonte externa"],
                                  decision_note="Font fallback", evidence=["dist/index.html:1"], depends_on=[])
        self.write("decisoes/TIP.json", tip)
        self.cli("status", "TIP-006", "verified", "--evidencia", ".gwm/evidencias/report.txt#fonte", "--metodo", "inspection")
        for i in range(1, 16):
            self.cli("gate", "G%02d" % i, "passed", "--evidencia", ".gwm/evidencias/report.txt:1", "--metodo", "executed_test")
        (self.g / "ENTREGA.md").write_text("Fixture sintético. Não é uma alegação de qualidade visual nem teste de navegador.\n" * 8)

    def test_new_default_is_sparse(self):
        self.cli("init")
        self.assertEqual(self.read("projeto.json")["perfil"], "enxuto")
        self.assertEqual(len(gwm.carregar_decisoes(self.g)), 0)
        self.assertIn("320x720", self.read("projeto.json")["viewports"])
        self.cli("init")
        self.cli("check")
        self.cli("check", "--final", ok=False)

    def test_legacy_profile_and_no_silent_migration(self):
        self.cli("init", "--perfil", "completo")
        self.assertEqual(len(gwm.carregar_decisoes(self.g)), 568)
        p = self.read("projeto.json")
        p.pop("perfil")
        self.write("projeto.json", p)
        self.cli("init")
        self.assertEqual(gwm.perfil_projeto(self.read("projeto.json")), "completo")
        before = (self.g / "projeto.json").read_bytes()
        self.cli("init", "--perfil", "enxuto", ok=False)
        self.assertEqual((self.g / "projeto.json").read_bytes(), before)
        tip = self.read("decisoes/TIP.json")
        tip["decisoes"].pop()
        self.write("decisoes/TIP.json", tip)
        self.assertIn("parâmetro sem registro", self.cli("check", ok=False))

    def test_compact_triage_is_additive_validated_and_not_verification(self):
        self.cli("init")
        self.cli("triagem", "TIP", "--ids", "TIP-006,TIP-009", "--motivo", "Carregamento e fallback")
        before = self.read("decisoes/TIP.json")["decisoes"]
        self.cli("triagem", "TIP", "--motivo", "Revisão do contrato")
        self.assertEqual(self.read("decisoes/TIP.json")["decisoes"], before)
        self.assertEqual([d["status"] for d in before], ["pending", "pending"])
        self.cli("triagem", "TIP", "--ids", "COR-003", "--motivo", "Outro domínio", ok=False)
        self.cli("triagem", "TIP", "--motivo", "", ok=False)
        self.assertIn("pending", self.cli("check", "--fase", "03", ok=False))

    def test_phase_and_final_still_require_actual_contract(self):
        self.ready_fixture()
        for phase in gwm.NOME_FASE:
            self.cli("fase", phase, "passed")
        self.cli("check", "--final")
        p = self.read("projeto.json")
        p["hipoteses"].pop()
        self.write("projeto.json", p)
        self.assertIn("hipóteses", self.cli("check", "--final", ok=False))

    def test_final_requires_all_gates_exactly_once(self):
        self.ready_fixture()
        gates = self.read("gates.json")
        self.write("gates.json", {"gates": []})
        self.assertIn("exatamente G01 a G15", self.cli("check", "--final", ok=False))
        gates["gates"][-1] = gates["gates"][0]
        self.write("gates.json", gates)
        self.assertIn("exatamente G01 a G15", self.cli("check", "--final", ok=False))

    def test_final_reports_documented_failed_gate_without_blocking_contract(self):
        self.ready_fixture()
        self.cli("gate", "G12", "failed", "--pendencia",
                 "Movimento reduzido não emulado no navegador; CSS inspecionado, cenário renderizado não verificado.")
        out = self.cli("check", "--final")
        self.assertIn("AVISO  Fase 06 (Verificação): gate G12", out)
        self.assertIn("não aprovado (failed), com pendência real registrada", out)
        self.assertIn("permanece sem aprovação de qualidade", out)
        self.assertIn("passed=14 · not_applicable=0 · failed=1 · pending=0", out)
        self.assertIn("Todos os 15 gates registrados como aprovados (passed): não.", out)
        self.assertIn("Resultado (final · integridade do contrato): OK · 0 erro(s), 1 aviso(s).", out)
        self.assertEqual(self.read("gates.json")["gates"][11]["status"], "failed")

    def test_final_still_blocks_failed_without_pending_record_and_pending_gate(self):
        self.ready_fixture()
        gates = self.read("gates.json")
        for status, pendencias, expected in [
                ("failed", [], "reprovado sem pendência real descrita"),
                ("pending", ["Limitação documentada não resolve gate sem resultado."], "sem resultado")]:
            with self.subTest(status=status):
                gates["gates"][11].update(status=status, pendencias=pendencias)
                self.write("gates.json", gates)
                out = self.cli("check", "--final", ok=False)
                self.assertIn("ERRO   Fase 06 (Verificação): gate G12", out)
                self.assertIn(expected, out)
                self.assertIn("Resultado (final · integridade do contrato): BLOQUEADO", out)
                self.assertIn("failed=%d · pending=%d" % (status == "failed", status == "pending"), out)
                self.assertNotIn("aceito no contrato", out)

    def test_final_all_passed_has_no_new_warnings(self):
        self.ready_fixture()
        out = self.cli("check", "--final")
        self.assertIn("passed=15 · not_applicable=0 · failed=0 · pending=0", out)
        self.assertIn("Todos os 15 gates registrados como aprovados (passed): sim.", out)
        self.assertIn("Resultado (final · integridade do contrato): OK · 0 erro(s), 0 aviso(s).", out)
        self.assertNotIn("AVISO", out)

    def test_final_reports_not_applicable_separately_from_passed(self):
        self.ready_fixture()
        self.cli("gate", "G12", "not_applicable", "--obs", "Recurso fora do escopo deste fixture.")
        out = self.cli("check", "--final")
        self.assertIn("passed=14 · not_applicable=1 · failed=0 · pending=0", out)
        self.assertIn("Todos os 15 gates registrados como aprovados (passed): não.", out)
        self.assertIn("0 erro(s), 0 aviso(s).", out)

    def test_active_decision_cannot_be_deleted_to_bypass_review(self):
        self.ready_fixture()
        tip = self.read("decisoes/TIP.json")
        tip["decisoes"] = []
        self.write("decisoes/TIP.json", tip)
        self.assertIn("selected_ids", self.cli("check", "--final", ok=False))

    def test_verification_requires_one_decision_and_existing_evidence(self):
        self.ready_fixture()
        for target in ["TIP:implemented", "TIP-006,TIP-009"]:
            self.assertIn("uma decisão", self.cli("status", target, "verified", "--evidencia",
                                                  ".gwm/evidencias/report.txt", "--metodo", "inspection", ok=False))
        self.cli("status", "TIP-006", "verified", "--evidencia", "missing.txt", "--metodo", "inspection", ok=False)
        self.cli("status", "TIP-006", "verified", "--evidencia", "missing.txt", "--metodo", "inspection", "--sem-arquivo", ok=False)
        self.cli("gate", "G01", "passed", "--evidencia", "missing.txt", "--metodo", "inspection", ok=False)
        (self.g / "evidencias/report.txt").unlink()
        out = self.cli("check", "--final", ok=False)
        self.assertIn("TIP[0] TIP-006: evidência local inexistente", out)
        self.assertIn("gate G01", out)

    def test_remote_implementation_reference_does_not_replace_local_observation(self):
        self.ready_fixture()
        tip = self.read("decisoes/TIP.json")
        tip["decisoes"][0].update(status="decided", evidence=[])
        self.write("decisoes/TIP.json", tip)
        self.cli("status", "TIP-006", "implemented", "--evidencia", "https://example.org/implementation")
        self.cli("status", "TIP-006", "verified", "--evidencia", ".gwm/evidencias/report.txt", "--metodo", "executed_test")
        self.cli("check")
        self.cli("check", "--final")
        tip = self.read("decisoes/TIP.json")
        self.assertEqual(tip["decisoes"][0]["evidence"][0], "https://example.org/implementation")
        tip["decisoes"][0]["evidence"].append("dist/index.html")
        self.write("decisoes/TIP.json", tip)
        (self.g / "evidencias/report.txt").unlink()
        self.assertIn("evidência local inexistente", self.cli("check", ok=False))

    def test_legacy_external_verification_and_invalid_observation_method_fail(self):
        self.ready_fixture()
        tip = self.read("decisoes/TIP.json")
        tip["decisoes"][0]["evidence"] = ["https://example.org/source"]
        self.write("decisoes/TIP.json", tip)
        self.assertIn("evidência local inexistente", self.cli("check", ok=False))
        tip["decisoes"][0]["evidence"] = ["dist/index.html", {"ref": ".gwm/evidencias/report.txt", "method": "assumed"}]
        self.write("decisoes/TIP.json", tip)
        self.assertIn("método de evidência observado inválido", self.cli("check", ok=False))
        tip["decisoes"][0]["evidence"] = ["dist/index.html", {"method": "inspection"}]
        self.write("decisoes/TIP.json", tip)
        self.assertIn("evidência local inexistente", self.cli("check", ok=False))

    def test_phase_requires_family_triage(self):
        self.ready_fixture()
        tip = self.read("decisoes/TIP.json")
        tip["triagem"]["status"] = "pending"
        self.write("decisoes/TIP.json", tip)
        self.assertIn("TIP sem triagem compacta", self.cli("check", "--fase", "03", ok=False))

    def test_delegation_has_only_selected_families_and_ids(self):
        self.ready_fixture()
        self.cli("delegacao", "--papel", "gwm-diretor-criativo", "--fase", "03", "--familias", "TIP,COR", "--objetivo", "Sistema")
        d = json.loads(next((self.g / "delegacoes").glob("*.json")).read_text())["delegation_contract"]
        self.assertEqual(d["parameter_ids"], ["TIP-006"])
        self.assertEqual(d["catalog_families"], ["COR", "TIP"])
        self.assertNotIn(".gwm/decisoes/ENG.json", d["input_artifacts"])

    def test_public_build_rejects_catalog_ids_in_comments_and_agent_names(self):
        self.cli("init")
        public = self.root / "dist"
        public.mkdir()
        for name, text in [("style.css", "/* TIP-016 */"), ("app.js", "// REV-004"),
                           ("index.html", "<p>gwm-conteudo-midia</p>"),
                           ("index.html", "<p>gwm-sistema-visual</p>")]:
            p = public / name
            p.write_text(text)
            self.cli("scan", str(public), ok=False)
            p.unlink()
        self.cli("scan", str(public))  # the working .gwm sibling is not public

    def test_public_build_rejects_nested_control_directory_even_when_empty(self):
        self.cli("init")
        public = self.root / "dist"
        leaked = public / "assets/cache/.gwm"
        leaked.mkdir(parents=True)
        self.assertIn("pasta interna .gwm", self.cli("scan", str(public), ok=False))
        (leaked / "contrato.json").write_text("{}")
        self.assertIn("pasta interna .gwm", self.cli("scan", str(public), ok=False))

    def test_prose_and_technical_placeholders_are_distinct(self):
        self.cli("init")
        public = self.root / "public"
        public.mkdir()
        p = public / "index.html"
        for text in ["todo mês", "Todo dia", "TODO MÊS", "TODO O CATÁLOGO", "todo café tem origem"]:
            p.write_text("<p>" + text + "</p>")
            self.assertFalse(gwm.MARCADORES_PROVISORIOS.search(text), text)
            self.cli("scan", str(public))
        for text in ["TODO:", "[TODO]", "TODO", "<p>TODO</p>", "// TODO implement", "<!-- TODO fill -->", "FIXME", "lorem ipsum"]:
            p.write_text(text)
            self.cli("scan", str(public), ok=False)


if __name__ == "__main__":
    unittest.main(verbosity=2)
