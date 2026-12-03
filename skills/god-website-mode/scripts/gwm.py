#!/usr/bin/env python3
"""gwm.py: ferramenta operacional do God Website Mode.

Consulta o catálogo original sem reescrevê-lo, mantém o contrato do projeto
em `.gwm/` e verifica mecanicamente as regras do contrato comum e as
condições de avanço de cada fase. Só usa a biblioteca padrão (Python 3.8+).

Uso rápido:
  gwm.py verify                    confere os catálogos (SHA-256)
  gwm.py init                      cria/completa .gwm/ no projeto atual
  gwm.py show nucleo               diretiva + roteamento + contrato comum + mapa
  gwm.py show TIP | TIP-016 | REV-029 | RAIL | gates | ...
  gwm.py ids TIP                   lista compacta para triagem
  gwm.py na CTL-031 CTL-032 --motivo "sem oferta comercial no escopo"
  gwm.py status <decision_id> implemented --evidencia src/styles/tokens.css
  gwm.py status <decision_id> verified --evidencia .gwm/evidencias/r1/home-390.png --metodo inspection
  gwm.py revisar <decision_id> --motivo "troca de família tipográfica"
  gwm.py impacto <decision_id>
  gwm.py delegacao --papel gwm-construtor --fase 05 --familias ENG,MOT --objetivo "..."
  gwm.py check --fase 03 | --final
  gwm.py fase 03 passed --evidencia .gwm/evidencias/amostra/
  gwm.py gate G07 passed --evidencia ... --metodo inspection
  gwm.py painel
  gwm.py scan dist/
  gwm.py contraste "#5b6470" "#ffffff"
  gwm.py midia public/assets
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
REF = SKILL_DIR / "references"
MESTRE = REF / "GOD_WEBSITE_MOD_PARAMETROS_MESTRES(1).md"
COMP_MD = REF / "GOD_WEBSITE_MOD_PARAMETROS_COMPLEMENTARES_01.md"
COMP_JSON = REF / "GOD_WEBSITE_MOD_PARAMETROS_COMPLEMENTARES_01.json"
CHECKSUMS = REF / "CHECKSUMS.sha256"
VERSAO_GWM = "1.1"
PERFIS = ("enxuto", "completo")

FAMILIAS = ["CON", "ART", "NAR", "COM", "ORQ", "TIP", "COR", "SUP", "CTL",
            "CPY", "DEM", "MID", "CMP", "RSP", "MOT", "ENG", "VAL"]
CONTAGEM_ESPERADA = {"CON": 26, "ART": 26, "NAR": 26, "COM": 26, "ORQ": 26,
                     "TIP": 42, "COR": 40, "SUP": 34, "CTL": 34, "CPY": 36,
                     "DEM": 28, "MID": 44, "CMP": 36, "RSP": 36, "MOT": 36,
                     "ENG": 36, "VAL": 36}

# Papéis exatamente como aparecem em "0. ROTEAMENTO DOS AGENTES".
PAPEIS = [
    "Orquestrador / diretor do projeto",
    "Estrategista de conteúdo e narrativa",
    "Diretor de arte / compositor",
    "Especialista em tipografia",
    "Especialista em cor e acabamento",
    "Produtor de mídia e dados demonstrativos",
    "Arquiteto de componentes",
    "Especialista em interação",
    "Integrador / construtor",
    "Revisor de qualidade",
]
AGENTE_DO_PAPEL = {
    "Orquestrador / diretor do projeto": "orquestrador (sessão principal)",
    "Estrategista de conteúdo e narrativa": "gwm-diretor-criativo",
    "Diretor de arte / compositor": "gwm-diretor-criativo",
    "Especialista em tipografia": "gwm-diretor-criativo",
    "Especialista em cor e acabamento": "gwm-diretor-criativo",
    "Produtor de mídia e dados demonstrativos": "gwm-diretor-criativo",
    "Arquiteto de componentes": "gwm-construtor",
    "Especialista em interação": "gwm-construtor",
    "Integrador / construtor": "gwm-construtor",
    "Revisor de qualidade": "gwm-revisor",
}
# Dono padrão de cada família (domínio principal no roteamento).
DONO_PADRAO = {
    "CON": "Orquestrador / diretor do projeto",
    "ORQ": "Orquestrador / diretor do projeto",
    "NAR": "Estrategista de conteúdo e narrativa",
    "CPY": "Estrategista de conteúdo e narrativa",
    "ART": "Diretor de arte / compositor",
    "COM": "Diretor de arte / compositor",
    "TIP": "Especialista em tipografia",
    "COR": "Especialista em cor e acabamento",
    "SUP": "Especialista em cor e acabamento",
    "MID": "Produtor de mídia e dados demonstrativos",
    "DEM": "Produtor de mídia e dados demonstrativos",
    "CMP": "Arquiteto de componentes",
    "CTL": "Arquiteto de componentes",
    "RSP": "Arquiteto de componentes",
    "MOT": "Especialista em interação",
    "ENG": "Integrador / construtor",
    "VAL": "Revisor de qualidade",
}
STATUS = ["pending", "decided", "implemented", "verified", "blocked", "not_applicable"]
ORIGENS = ["user_input", "project_decision", "content_fact", "demo_data", "runtime_observation"]
METODOS = ["inspection", "executed_test"]

# Variáveis de alto nível da seção 2.1.
VARIAVEIS_SITE = ["site.purpose", "site.protagonist", "site.visual_thesis", "site.reading_mode",
                  "site.expression_axes", "site.signature", "site.information_density",
                  "site.composition_logic", "site.media_logic", "site.motion_logic"]
# Ficha obrigatória de cada seção (2.4).
CAMPOS_SECAO = ["id", "question", "contribution", "protagonist", "content", "layout", "density",
                "surface", "typography", "media", "interaction", "responsive",
                "previous_relation", "next_relation", "acceptance"]
# Mapa de ritmo (2.6) + silhueta para o controle de repetição.
CAMPOS_RITMO = ["secao", "protagonista", "eixo_alinhamento", "fundo", "densidade",
                "escala_dominante", "proporcao_midia", "interacao", "silhueta"]
CAMPOS_HIPOTESE = ["id", "protagonista", "silhueta", "organizacao_leitura",
                   "tratamento_midia", "gesto_identidade"]

# Fase 01: parâmetros CON de contexto, limites e dependências.
CON_CONTEXTO = ["CON-%03d" % n for n in list(range(1, 11)) + list(range(19, 24))]
FAMILIAS_POR_FASE = {
    "01": [],
    "02": ["CON", "ART", "NAR"],
    "03": ["TIP", "COR", "SUP", "CTL"],
    "04": ["COM", "CPY", "DEM", "MID", "CMP", "RSP"],
    "05": ["ENG", "MOT", "ORQ"],
    "06": ["VAL"],
}
NOME_FASE = {"01": "Contexto", "02": "Concepção", "03": "Sistema", "04": "Composição",
             "05": "Construção", "06": "Verificação"}
CONDICAO_FASE = {
    "01": "Lacunas classificadas; tarefas independentes liberadas.",
    "02": "Escolha explicitada em decisões de forma, mídia e linguagem.",
    "03": "Amostra renderizada com conteúdo e mídia representativos.",
    "04": "Nenhuma região depende de um bloco vazio ou de um “depois preenche”.",
    "05": "Projeto executável com fluxos completos no escopo.",
    "06": "Gates passam ou há pendência real descrita sem alegação de conclusão indevida.",
}
CLASSES_LACUNA = ["bloqueio", "hipotese_reversivel", "pergunta_ao_usuario", "resolvida"]
GRAVIDADES = ["bloqueio", "maior", "menor"]
STATUS_ISSUE = ["aberta", "corrigida", "verificada", "pendencia_real"]
STATUS_GATE = ["pending", "passed", "failed", "not_applicable"]

# TODO is a technical marker only when delimited or inside a comment.
# Portuguese prose such as "todo mês" and "TODO O CATÁLOGO" is legitimate.
TODO_TECNICO = r"(?:\bTODO\b(?=\s*(?:[:\[()\]]|$|<|[*/]))|(?://|/\*|<!--)\s*TODO\b)"
MARCADORES_PROVISORIOS = re.compile(
    TODO_TECNICO + r"|lorem ipsum|\bFIXME\b|\bTBD\b|\bXXX\b|depois preenche|\ba definir\b|"
    r"\[inserir|inserir aqui|texto aqui|your text here|placeholder text|texto provis[oó]rio",
    re.IGNORECASE)
# Na varredura do conteúdo público estes só geram aviso: podem ser legítimos no texto final.
MARCADORES_FRACOS = re.compile(r"\ba definir\b|coming soon|\bem breve\b", re.IGNORECASE)
MARCADORES_FORTES = re.compile(
    TODO_TECNICO + r"|lorem ipsum|\bFIXME\b|\bTBD\b|\bXXX\b|depois preenche|"
    r"\[inserir|inserir aqui|texto aqui|your text here|placeholder text|texto provis[oó]rio",
    re.IGNORECASE)
ID_CATALOGO = re.compile(r"\b(?:%s|REV)-\d{3}\b" % "|".join(FAMILIAS))
MARCADORES_INTERNOS = re.compile(
    r"decision_id|catalog_id|delegation_contract|\.gwm/|gwm-diretor|gwm-construtor|gwm-revisor|"
    r"gwm-conteudo-midia|gwm-sistema-visual|God Website Mod|hero premium|se[cç][aã]o de prova social|agente de copy", re.IGNORECASE)
EXT_IMAGEM = re.compile(r"[\w./-]+\.(?:png|jpe?g|webp|avif|gif|svg|mp4|webm|woff2?|ttf|otf)\b", re.I)


# ----------------------------------------------------------------- utilidades

def agora():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def ler_texto(p):
    return Path(p).read_text(encoding="utf-8")


def ler_json(p):
    try:
        return json.loads(ler_texto(p))
    except json.JSONDecodeError as e:
        raise SystemExit("JSON inválido em %s: linha %d, coluna %d: %s" % (p, e.lineno, e.colno, e.msg))


def gravar_json(p, dados):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(p)


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for bloco in iter(lambda: f.read(65536), b""):
            h.update(bloco)
    return h.hexdigest()


def vazio(v):
    if v is None:
        return True
    if isinstance(v, str):
        return not v.strip()
    if isinstance(v, (list, dict)):
        return len(v) == 0
    return False


def familia_de(cid):
    return cid.split("-")[0] if cid and "-" in cid else None


# ------------------------------------------------------------------ catálogo

def _celulas(linha):
    partes = linha.strip().strip("|").split(" | ")
    return [c.strip() for c in partes]


def _nivel(linha):
    m = re.match(r"^(#{1,6}) ", linha)
    return len(m.group(1)) if m else 0


class Catalogo:
    def __init__(self):
        self.mestre_linhas = ler_texto(MESTRE).splitlines()
        self.comp_linhas = ler_texto(COMP_MD).splitlines()
        self.comp = json.loads(ler_texto(COMP_JSON))
        self.params = {}
        rx = re.compile(r"^\| ([A-Z]{3}-\d{3}) \|")
        for i, l in enumerate(self.mestre_linhas):
            m = rx.match(l)
            if m:
                c = _celulas(l)
                self.params[c[0]] = {"id": c[0], "familia": familia_de(c[0]), "parametro": c[1],
                                     "regra": c[2], "aceite": c[3], "linha": i + 1}
        self.rev = {p["catalog_id"]: p for p in self.comp["parameters"]}
        self.grupos = {g["code"]: g for g in self.comp["groups"]}

    # -- seções por título
    def secao(self, linhas, titulo, ate_nivel=None, sem_subsecoes=False):
        for i, l in enumerate(linhas):
            if l.strip() == titulo.strip() or (l.startswith("#") and l.strip().startswith(titulo.strip())):
                nivel = _nivel(l)
                limite = ate_nivel or nivel
                fim = len(linhas)
                for j in range(i + 1, len(linhas)):
                    n = _nivel(linhas[j])
                    if n and (n <= limite or (sem_subsecoes and n > nivel)):
                        fim = j
                        break
                trecho = linhas[i:fim]
                while trecho and trecho[-1].strip() in ("", "---"):
                    trecho.pop()
                return "\n".join(trecho)
        raise KeyError(titulo)

    def m(self, titulo, **kw):
        return self.secao(self.mestre_linhas, titulo, **kw)

    def c(self, titulo, **kw):
        return self.secao(self.comp_linhas, titulo, **kw)

    def intro_modulo(self, fam):
        if fam in ("CON", "ART", "NAR", "COM", "ORQ"):
            return [self.m("## Parâmetros de concepção original e coordenação criativa", sem_subsecoes=True)]
        if fam in ("TIP", "COR", "SUP", "CTL"):
            return [self.m("## SISTEMA VISUAL: TIPOGRAFIA, COR, SUPERFÍCIES E CONTROLES", sem_subsecoes=True)]
        if fam in ("CPY", "DEM", "MID", "CMP"):
            return [self.m("## Parâmetros de conteúdo, demonstrações, mídia e componentes", sem_subsecoes=True),
                    self.m("### Contrato deste domínio")]
        return [self.m("## Execução de websites originais: responsividade, movimento, engenharia e validação",
                       sem_subsecoes=True),
                self.m("### Como resolver estes parâmetros")]

    def anexos_modulo(self, fam):
        if fam in ("TIP", "COR", "SUP", "CTL"):
            return [self.m("### Fontes técnicas deste bloco")]
        if fam in ("CPY", "DEM", "MID", "CMP"):
            return [self.m("### Estrutura de dados exigida para entidades editoriais"),
                    self.m("### Resolução conjunta obrigatória")]
        if fam in ("RSP", "MOT", "ENG", "VAL"):
            return [self.m("### Fontes primárias e limites de interpretação")]
        return []

    def bloco_familia(self, fam):
        for l in self.mestre_linhas:
            if re.match(r"^### %s\b" % fam, l):
                return self.m(l)
        raise KeyError(fam)

    def cabecalho_familia(self, fam):
        """Título da família + parágrafo de responsável (sem a tabela)."""
        bloco = self.bloco_familia(fam).splitlines()
        out = []
        for l in bloco:
            if l.startswith("| ID") or l.startswith("|---") or l.startswith("| ---"):
                break
            out.append(l)
        return "\n".join(out).rstrip()

    def ids_familia(self, fam):
        return sorted(k for k, v in self.params.items() if v["familia"] == fam)

    def texto_param(self, pid):
        p = self.params[pid]
        return ("%s\n\n**%s** · %s\n- Regra de resolução/valor: %s\n- Teste de aceitação: %s\n"
                "(arquivo mestre, linha %d)") % (self.cabecalho_familia(p["familia"]), p["id"],
                                                  p["parametro"], p["regra"], p["aceite"], p["linha"])

    def texto_rev(self, rid):
        p = self.rev[rid]
        sec = self.c("### %s:" % rid)
        extra = ["", "Grupo: %s (%s) · Dono: %s · Classe: %s" % (p["group_code"], p["group"], p["owner"], p["kind"]),
                 "Parâmetros-base relacionados (leia-os também):"]
        for b in p["related_base_ids"]:
            if b in self.params:
                extra.append("  - %s · %s" % (b, self.params[b]["parametro"]))
            else:
                extra.append("  - %s" % b)
        return sec + "\n" + "\n".join(extra)

    def gates(self):
        sec = self.m("### Gates de qualidade da criação original").splitlines()
        out = []
        for l in sec:
            if re.match(r"^\| G\d\d ", l):
                c = _celulas(l)
                gid, nome = c[0].split(" · ", 1)
                out.append({"id": gid, "nome": nome, "condicao": c[1], "evidencia_exigida": c[2]})
        return out


SECOES_NOMEADAS = {
    # arquivo mestre
    "diretiva": ("m", "## DIRETIVA DE EXECUÇÃO"),
    "roteamento": ("m", "## 0. ROTEAMENTO DOS AGENTES"),
    "contrato": ("m", "## 1. CONTRATO COMUM DOS PARÂMETROS"),
    "motor": ("m", "## 2. MOTOR DE CONCEPÇÃO PARAMÉTRICA"),
    "variaveis": ("m", "### 2.1 Resolver o projeto em variáveis de alto nível"),
    "exploracao": ("m", "### 2.2 Exploração interna antes da escolha"),
    "estetica": ("m", "### 2.3 Converter linguagem estética em decisões"),
    "ficha": ("m", "### 2.4 Ficha obrigatória de cada seção"),
    "geometria": ("m", "### 2.5 Geometria implementável"),
    "ritmo": ("m", "### 2.6 Mapa de ritmo da página"),
    "texto-espaco": ("m", "### 2.7 Interdependência entre texto e espaço"),
    "mapa": ("m", "## 3. MAPA DO CATÁLOGO"),
    "saida": ("m", "## CONTRATOS DE SAÍDA, CORREÇÃO E ENTREGA"),
    "saida-agente": ("m", "### Contrato de saída de cada agente"),
    "delegacao": ("m", "### Anatomia de uma tarefa delegada"),
    "formato": ("m", "### Formato de uma decisão resolvida"),
    "gates": ("m", "### Gates de qualidade da criação original"),
    "diagnostico": ("m", "### Diagnóstico de resultado genérico e ação corretiva"),
    "refinamento": ("m", "### Ordem prática de refinamento"),
    "divergencia": ("m", "### Relatório de divergência executável"),
    "pacote": ("m", "### Pacote final de um projeto produzido com estes parâmetros"),
    "conclusao": ("m", "### Regra de conclusão"),
    "entidades": ("m", "### Estrutura de dados exigida para entidades editoriais"),
    "conjunta": ("m", "### Resolução conjunta obrigatória"),
    "fontes-visual": ("m", "### Fontes técnicas deste bloco"),
    "fontes-execucao": ("m", "### Fontes primárias e limites de interpretação"),
    # arquivo complementar
    "rev-uso": ("c", "## 1. Como usar este arquivo na skill"),
    "rev-referencias": ("c", "## 2. O que cada referência acrescentou"),
    "rev-mapa": ("c", "## 3. Mapa dos módulos e roteamento"),
    "receitas": ("c", "## 5. Receitas de implementação derivadas"),
    "rev-amostras": ("c", "## 6. Amostras medidas nas referências"),
    "rev-evidencias": ("c", "## 7. Registro de evidências"),
    "rev-criterios": ("c", "## 8. Critérios de revisão da expansão"),
    "rev-consolidacao": ("c", "## 9. O que foi fundido ou permaneceu na base"),
    "rev-fontes": ("c", "## 10. Fontes e rastreabilidade"),
}


def cmd_show(args):
    cat = Catalogo()
    saidas = []
    for alvo in args.alvo:
        a = alvo.strip()
        au = a.upper()
        al = a.lower()
        if al == "nucleo":
            titulo = "\n".join(cat.mestre_linhas[:4])
            saidas.append("\n\n".join([titulo, cat.m("## DIRETIVA DE EXECUÇÃO"),
                                       cat.m("## 0. ROTEAMENTO DOS AGENTES"),
                                       cat.m("## 1. CONTRATO COMUM DOS PARÂMETROS"),
                                       cat.m("## 3. MAPA DO CATÁLOGO")]))
        elif al in SECOES_NOMEADAS:
            fonte, titulo = SECOES_NOMEADAS[al]
            saidas.append(cat.m(titulo) if fonte == "m" else cat.c(titulo))
        elif au in FAMILIAS:
            partes = cat.intro_modulo(au) + [cat.bloco_familia(au)] + cat.anexos_modulo(au)
            saidas.append("\n\n".join(partes))
        elif re.fullmatch(r"[A-Z]{3}-\d{3}", au) and au in cat.params:
            saidas.append(cat.texto_param(au))
        elif re.fullmatch(r"REV-\d{3}", au) and au in cat.rev:
            saidas.append(cat.texto_rev(au))
        elif au in cat.grupos:
            g = cat.grupos[au]
            sec = None
            for l in cat.comp_linhas:
                if l.startswith("## 4.") and g["name"] in l:
                    sec = cat.c(l)
                    break
            saidas.append(sec or "Grupo %s não encontrado no Markdown." % au)
        elif au == "REV":
            saidas.append(cat.c("## 4. Catálogo de parâmetros complementares", ate_nivel=2))
        else:
            raise SystemExit("Alvo desconhecido: %s. Use um ID (TIP-016, REV-029), família (TIP), grupo REV "
                             "(%s) ou: nucleo, %s" % (alvo, ", ".join(cat.grupos), ", ".join(SECOES_NOMEADAS)))
    print("\n\n---\n\n".join(saidas))


def cmd_ids(args):
    cat = Catalogo()
    for alvo in args.alvo:
        au = alvo.upper()
        if au in FAMILIAS:
            print("# %s · dono padrão: %s → %s" % (au, DONO_PADRAO[au], AGENTE_DO_PAPEL[DONO_PADRAO[au]]))
            for pid in cat.ids_familia(au):
                print("%s  %s" % (pid, cat.params[pid]["parametro"]))
        elif au == "REV" or au in cat.grupos:
            for rid, p in sorted(cat.rev.items()):
                if au == "REV" or p["group_code"] == au:
                    print("%s  [%s] %s · ativar quando: %s" % (rid, p["group_code"], p["title"], p["activation"]))
        else:
            raise SystemExit("Use uma família (%s), REV ou um grupo REV (%s)." % (", ".join(FAMILIAS), ", ".join(cat.grupos)))
        print()


def cmd_verify(args):
    ok = True
    if not CHECKSUMS.exists():
        print("CHECKSUMS.sha256 ausente.")
        return 1
    for l in ler_texto(CHECKSUMS).splitlines():
        if not l.strip():
            continue
        dig, nome = l.split(None, 1)
        nome = nome.strip().lstrip("*")
        p = REF / nome
        if not p.exists():
            print("AUSENTE   %s" % nome)
            ok = False
        elif sha256(p) != dig:
            print("ALTERADO  %s" % nome)
            ok = False
        else:
            print("OK        %s" % nome)
    cat = Catalogo()
    cont = {}
    for v in cat.params.values():
        cont[v["familia"]] = cont.get(v["familia"], 0) + 1
    for f, n in CONTAGEM_ESPERADA.items():
        if cont.get(f) != n:
            print("CONTAGEM  %s: esperado %d, lido %s" % (f, n, cont.get(f)))
            ok = False
    if len(cat.params) != 568 or len(cat.rev) != 75:
        print("CONTAGEM  total: %d mestres, %d complementares" % (len(cat.params), len(cat.rev)))
        ok = False
    base = cat.comp.get("base_catalog", {}).get("sha256")
    if base and base != sha256(MESTRE):
        print("VÍNCULO   o complementar referencia outro arquivo mestre (sha256 divergente)")
        ok = False
    print("%d parâmetros mestres + %d complementares = %d definições. %s" % (
        len(cat.params), len(cat.rev), len(cat.params) + len(cat.rev), "Catálogo íntegro." if ok else "FALHA."))
    return 0 if ok else 1


# ------------------------------------------------------------ contrato .gwm

def raiz(args):
    return Path(getattr(args, "raiz", None) or os.getcwd()).resolve()


def gwm(args):
    return raiz(args) / ".gwm"


def exigir_gwm(args):
    g = gwm(args)
    if not (g / "projeto.json").exists():
        raise SystemExit("Não há .gwm/projeto.json em %s. Rode `gwm.py init` na raiz do projeto." % raiz(args))
    return g


def perfil_projeto(proj):
    """Legacy contracts keep complete coverage until explicitly migrated outside init."""
    perfil = proj.get("perfil", "completo")
    if perfil not in PERFIS:
        raise SystemExit("perfil inválido: %r (use enxuto ou completo)" % perfil)
    return perfil


def registro_pendente(cat, pid):
    fam = familia_de(pid)
    return {"catalog_id": pid, "parametro": cat.params[pid]["parametro"], "decision_id": pid,
            "applies": None, "owner": DONO_PADRAO[fam], "status": "pending", "revision": 0}


def esqueleto_projeto(cat, perfil="enxuto"):
    return {
        "gwm_versao": VERSAO_GWM,
        "perfil": perfil,
        "skill_dir": str(SKILL_DIR),
        "catalogo": {"mestre_sha256": sha256(MESTRE), "complementar_md_sha256": sha256(COMP_MD),
                     "complementar_json_sha256": sha256(COMP_JSON)},
        "criado_em": agora(),
        "revisao_contrato": 1,
        "fase_atual": "01",
        "ambiente": {"runtime": None, "subagentes": None, "navegador_para_evidencia": None,
                     "geracao_de_imagem": None, "rede": None, "observacoes": ""},
        "contexto": {
            "pedido": "", "negocio_ou_produto": "",
            "escopo": {"paginas": [], "fora_do_escopo": []},
            "publico": "", "acao_principal": "", "idioma_e_locale": "",
            "restricoes": [], "materiais_disponiveis": [], "conteudo_conhecido": [],
            "lacunas": [],
        },
        "variaveis": {v: {"value": None, "revision": 0, "consequencia": ""} for v in VARIAVEIS_SITE},
        "concepcao_permitida": True,
        "hipoteses": [],
        "conceito": {"escolhido": None, "criterios": [], "justificativa": "", "descartes": []},
        "traducoes_esteticas": [],
        "viewports": ["320x720", "390x844", "768x1024", "1440x900"],
        "mecanismos_complementares": [],
        "execucao": {"stack": None, "comando_instalar": None, "comando_dev": None, "comando_build": None,
                     "url_local": None, "pasta_publica": None, "ultimo_build": None},
        "fases": {f: {"nome": NOME_FASE[f], "condicao": CONDICAO_FASE[f], "status": "pending",
                      "evidencia": [], "data": None} for f in NOME_FASE},
        "pendencias": [],
        "historico": [{"data": agora(), "evento": "init", "revisao_contrato": 1}],
    }


def cmd_init(args):
    cat = Catalogo()
    g = gwm(args)
    criados = []
    (g / "decisoes").mkdir(parents=True, exist_ok=True)
    (g / "delegacoes").mkdir(exist_ok=True)
    (g / "evidencias").mkdir(exist_ok=True)
    if not (g / "projeto.json").exists():
        gravar_json(g / "projeto.json", esqueleto_projeto(cat, args.perfil or "enxuto"))
        criados.append("projeto.json")
    else:
        proj = ler_json(g / "projeto.json")
        if args.perfil and args.perfil != perfil_projeto(proj):
            raise SystemExit("Este projeto já usa perfil %s. init não altera o perfil nem apaga decisões existentes." % perfil_projeto(proj))
        if proj.get("skill_dir") != str(SKILL_DIR):
            proj["skill_dir"] = str(SKILL_DIR)
            gravar_json(g / "projeto.json", proj)
            criados.append("projeto.json (skill_dir atualizado)")
    perfil = perfil_projeto(ler_json(g / "projeto.json"))
    if not (g / "secoes.json").exists():
        gravar_json(g / "secoes.json", {"paginas": [], "mapa_de_ritmo": []})
        criados.append("secoes.json")
    for fam in FAMILIAS:
        p = g / "decisoes" / ("%s.json" % fam)
        if p.exists():
            continue
        dono = DONO_PADRAO[fam]
        gravar_json(p, {
            "familia": fam,
            "dono_padrao": dono,
            "agente": AGENTE_DO_PAPEL[dono],
            "triagem": {"status": "pending", "motivo": "", "selected_ids": []},
            "decisoes": [registro_pendente(cat, pid) for pid in cat.ids_familia(fam)]
                        if perfil == "completo" else [],
        })
        criados.append("decisoes/%s.json" % fam)
    p = g / "decisoes" / "REV.json"
    if not p.exists():
        gravar_json(p, {"familia": "REV", "nota": "Somente mecanismos complementares ativados. "
                        "Cada entrada segue o contrato comum.", "decisoes": []})
        criados.append("decisoes/REV.json")
    if not (g / "gates.json").exists():
        gravar_json(g / "gates.json", {"gates": [dict(x, status="pending", metodo=None, evidencia=[],
                                                       observacao="", pendencias=[]) for x in cat.gates()],
                                       "criterios_expansao": []})
        criados.append("gates.json")
    if not (g / "issues.json").exists():
        gravar_json(g / "issues.json", {"issues": []})
        criados.append("issues.json")
    leia = g / "LEIA.md"
    if not leia.exists():
        leia.write_text(
            "# .gwm: artefatos de trabalho do God Website Mode\n\n"
            "Contrato do projeto, decisões, delegações, evidências e divergências. "
            "Nada desta pasta é conteúdo público: não publique `.gwm/` junto com o site (ORQ-022).\n",
            encoding="utf-8")
        criados.append("LEIA.md")
    print("Contrato em %s · perfil %s" % (g, perfil))
    print("Criados: " + (", ".join(criados) if criados else "nada (já existia; nada foi sobrescrito)"))
    print("skill_dir: %s" % SKILL_DIR)


def cmd_triagem(args):
    """Record why a family needs explicit decisions; absence is not a verification claim."""
    g = exigir_gwm(args)
    proj = ler_json(g / "projeto.json")
    if perfil_projeto(proj) != "enxuto":
        raise SystemExit("triagem compacta é exclusiva do perfil enxuto; mantenha os registros completos neste projeto.")
    if vazio(args.motivo):
        raise SystemExit("triagem exige --motivo concreto, inclusive quando não precisa de registro individual.")
    cat = Catalogo()
    ids = list(dict.fromkeys(x.strip().upper() for x in (args.ids or "").split(",") if x.strip()))
    for pid in ids:
        if pid not in cat.params or familia_de(pid) != args.familia:
            raise SystemExit("ID %s não pertence à família %s." % (pid, args.familia))
    p = g / "decisoes" / (args.familia + ".json")
    dados = ler_json(p)
    existentes = {e.get("catalog_id") for e in dados.get("decisoes", [])}
    dados.setdefault("decisoes", []).extend(registro_pendente(cat, pid) for pid in ids if pid not in existentes)
    # Selection is additive: re-triage never deletes work or silently waives active decisions.
    selecionados = sorted({e.get("catalog_id") for e in dados["decisoes"]})
    dados["triagem"] = {"status": "revisada", "motivo": args.motivo,
                         "selected_ids": selecionados, "data": agora()}
    gravar_json(p, dados)
    print("%s: triagem registrada; %d parâmetro(s) com registro individual. Isso não declara verificação." %
          (args.familia, len(selecionados)))


def carregar_decisoes(g):
    tudo = []
    for fam in FAMILIAS + ["REV"]:
        p = g / "decisoes" / ("%s.json" % fam)
        if not p.exists():
            continue
        dados = ler_json(p)
        for i, e in enumerate(dados.get("decisoes", [])):
            tudo.append((fam, i, e))
    return tudo


def indice_revisoes(g, decisoes=None):
    proj = ler_json(g / "projeto.json")
    idx = {}
    for k, v in proj.get("variaveis", {}).items():
        idx[k] = v.get("revision", 0)
    for fam, i, e in (decisoes if decisoes is not None else carregar_decisoes(g)):
        if e.get("decision_id"):
            idx[e["decision_id"]] = e.get("revision", 0)
    sec = g / "secoes.json"
    if sec.exists():
        for pag in ler_json(sec).get("paginas", []):
            for s in pag.get("secoes", []):
                if s.get("id"):
                    idx.setdefault(s["id"], s.get("revision", 1))
    return idx


def localizar(g, decision_id):
    """Devolve (caminho, dados, índice) da decisão; variáveis site.* usam projeto.json."""
    for fam in FAMILIAS + ["REV"]:
        p = g / "decisoes" / ("%s.json" % fam)
        if not p.exists():
            continue
        dados = ler_json(p)
        for i, e in enumerate(dados.get("decisoes", [])):
            if e.get("decision_id") == decision_id:
                return p, dados, i
    return None, None, None


def evidencia_local_existe(g, referencia):
    ref = referencia.get("ref") if isinstance(referencia, dict) else referencia
    if not isinstance(ref, str) or not ref.strip() or re.match(r"^[a-z]+://", ref, re.I):
        return False
    caminho = re.sub(r":\d+(?:-\d+)?$", "", ref.split("#", 1)[0])
    return (raiz_de(g) / caminho).is_file()


def validar_registro(e, cat, idx, erros, avisos, onde, g):
    cid = e.get("catalog_id")
    did = e.get("decision_id")
    st = e.get("status")
    if not cid or (cid not in cat.params and cid not in cat.rev):
        erros.append("%s: catalog_id inexistente no catálogo: %r" % (onde, cid))
    if vazio(did):
        erros.append("%s: decision_id vazio" % onde)
    if st not in STATUS:
        erros.append("%s: status inválido %r (use %s)" % (onde, st, ", ".join(STATUS)))
        return
    ap = e.get("applies")
    if st == "pending":
        if ap is False:
            erros.append("%s: applies:false exige status not_applicable" % onde)
        return
    if ap is False and st != "not_applicable":
        erros.append("%s: applies:false exige status not_applicable" % onde)
    if st == "not_applicable":
        if ap is not False:
            erros.append("%s: not_applicable exige applies:false" % onde)
        if vazio(e.get("decision_note")):
            erros.append("%s: not_applicable exige motivo em decision_note" % onde)
        return
    if ap is not True:
        erros.append("%s: status %s exige applies:true" % (onde, st))
    if vazio(e.get("owner")):
        erros.append("%s: owner vazio" % onde)
    elif e["owner"] not in PAPEIS:
        avisos.append("%s: owner %r não é um dos 10 papéis do roteamento" % (onde, e["owner"]))
    if not isinstance(e.get("revision"), int) or e.get("revision", 0) < 1:
        erros.append("%s: revision deve ser inteiro ≥ 1 depois de decidir" % onde)
    if st == "blocked":
        if vazio(e.get("decision_note")) or (vazio(e.get("depends_on")) and vazio(e.get("blocked_by"))):
            erros.append("%s: blocked exige a dependência concreta (depends_on/blocked_by) e decision_note" % onde)
        return
    # decided / implemented / verified
    if "value" not in e:
        erros.append("%s: falta o campo value" % onde)
    else:
        v = e["value"]
        dado = v.get("data") if isinstance(v, dict) and "data" in v else v
        if dado is None and vazio(e.get("decision_note")):
            erros.append("%s: value nulo só é válido com ausência deliberada justificada em decision_note" % onde)
        if isinstance(dado, str) and MARCADORES_PROVISORIOS.search(dado):
            erros.append("%s: value contém marcador provisório (%s)" % (onde, MARCADORES_PROVISORIOS.search(dado).group(0)))
    if e.get("origin") not in ORIGENS:
        erros.append("%s: origin inválida %r (use %s)" % (onde, e.get("origin"), ", ".join(ORIGENS)))
    if not isinstance(e.get("scope"), dict):
        erros.append("%s: scope deve ser objeto (pages, components, viewport_ranges, states)" % onde)
    if vazio(e.get("acceptance")):
        erros.append("%s: acceptance vazio (condições observáveis)" % onde)
    if vazio(e.get("decision_note")):
        avisos.append("%s: sem decision_note" % onde)
    for d in e.get("depends_on") or []:
        alvo = d.get("decision_id") if isinstance(d, dict) else None
        if not alvo:
            erros.append("%s: depends_on precisa de {decision_id, revision}" % onde)
            continue
        if alvo not in idx:
            erros.append("%s: depends_on aponta para decisão inexistente %r" % (onde, alvo))
            continue
        if d.get("revision") is None:
            erros.append("%s: depends_on %s sem revision consumida" % (onde, alvo))
        elif d.get("revision") < idx[alvo]:
            erros.append("%s: dependência desatualizada: consumiu %s r%s, vigente r%s; revalidar" % (
                onde, alvo, d.get("revision"), idx[alvo]))
    if st == "implemented" and vazio(e.get("evidence")):
        avisos.append("%s: implemented sem referência de arquivo/teste em evidence" % onde)
    if st == "verified":
        if vazio(e.get("evidence")):
            erros.append("%s: verified exige evidência efetiva" % onde)
        evidencias = e.get("evidence") or []
        observadas = [ref for ref in evidencias if isinstance(ref, dict) and "method" in ref]
        # Typed observations are the verification proof; earlier implementation
        # references may legitimately be remote. Legacy untyped records must
        # still supply only existing local evidence, never just an external URL.
        for ref in observadas or evidencias:
            if isinstance(ref, dict) and "method" in ref and ref["method"] not in METODOS:
                erros.append("%s: método de evidência observado inválido: %r" % (onde, ref["method"]))
            if not evidencia_local_existe(g, ref):
                erros.append("%s: evidência local inexistente ou não é arquivo: %r" % (onde, ref))
        va = e.get("verified_against") or {}
        if va.get("self_revision") != e.get("revision"):
            erros.append("%s: verified_against.self_revision (%s) ≠ revision (%s): verificação de outra versão" % (
                onde, va.get("self_revision"), e.get("revision")))
        vdeps = {x.get("decision_id"): x.get("revision") for x in (va.get("dependencies") or []) if isinstance(x, dict)}
        for d in e.get("depends_on") or []:
            alvo = d.get("decision_id") if isinstance(d, dict) else None
            if alvo in idx and vdeps.get(alvo) != idx[alvo]:
                erros.append("%s: verificação não cobre %s r%s (verificado contra r%s)" % (
                    onde, alvo, idx[alvo], vdeps.get(alvo)))


def checar(g, fase=None, final=False):
    cat = Catalogo()
    erros, avisos = [], []
    proj = ler_json(g / "projeto.json")
    decisoes = carregar_decisoes(g)
    idx = indice_revisoes(g, decisoes)

    perfil = perfil_projeto(proj)

    # unicidade e cobertura
    vistos = {}
    por_cid = {}
    for fam, i, e in decisoes:
        onde = "%s[%d] %s" % (fam, i, e.get("decision_id") or e.get("catalog_id"))
        did = e.get("decision_id")
        if did in vistos:
            erros.append("%s: decision_id duplicado (também em %s)" % (onde, vistos[did]))
        vistos[did] = onde
        if fam != "REV" and familia_de(e.get("catalog_id")) != fam:
            erros.append("%s: catalog_id em arquivo de outra família" % onde)
        por_cid.setdefault(e.get("catalog_id"), []).append(e)
        validar_registro(e, cat, idx, erros, avisos, onde, g)
    if perfil == "completo":
        for pid in cat.params:
            if pid not in por_cid:
                erros.append("%s: parâmetro sem registro (precisa ser triado: decisão ou not_applicable)" % pid)
    else:
        for fam in FAMILIAS:
            arquivo = g / "decisoes" / (fam + ".json")
            if not arquivo.exists():
                erros.append("%s: arquivo de família ausente; rode init para completar a estrutura" % fam)
                continue
            dados = ler_json(arquivo)
            tri = dados.get("triagem", {})
            if tri.get("status") == "revisada":
                selecionados = tri.get("selected_ids", [])
                ativos = {e.get("catalog_id") for e in dados.get("decisoes", [])}
                if not isinstance(selecionados, list) or set(selecionados) != ativos:
                    erros.append("%s: selected_ids da triagem não corresponde aos registros ativos; refaça triagem" % fam)
                if vazio(tri.get("motivo")):
                    erros.append("%s: triagem revisada sem motivo" % fam)
    for v in VARIAVEIS_SITE:
        if v in vistos:
            erros.append("%s: decision_id reservado para variável de projeto" % v)

    def pendentes(fams=None, ids=None):
        out = []
        for fam, i, e in decisoes:
            if fams and fam not in fams:
                continue
            if ids and e.get("catalog_id") not in ids:
                continue
            if e.get("status") == "pending":
                out.append(e.get("decision_id"))
        return out

    def exigir_triagem(fams=None, ids=None, rotulo=""):
        if perfil == "enxuto":
            relevantes = fams or (sorted({familia_de(pid) for pid in ids}) if ids else FAMILIAS)
            for fam in relevantes:
                arquivo = g / "decisoes" / (fam + ".json")
                tri = ler_json(arquivo).get("triagem", {}) if arquivo.exists() else {}
                if tri.get("status") != "revisada" or vazio(tri.get("motivo")):
                    erros.append("%s: %s sem triagem compacta com motivo; use gwm triagem" % (rotulo, fam))
        p = pendentes(fams, ids)
        if p:
            erros.append("%s: %d decisões ainda pending: %s%s" % (
                rotulo, len(p), ", ".join(p[:12]), " …" if len(p) > 12 else ""))

    fases = [fase] if fase else []
    if final:
        fases = ["01", "02", "03", "04", "05", "06"]
    ctx = proj.get("contexto", {})
    for f in fases:
        r = "Fase %s (%s)" % (f, NOME_FASE[f])
        anteriores = [x for x in NOME_FASE if x < f]
        for a in anteriores:
            if proj["fases"].get(a, {}).get("status") != "passed" and not final:
                avisos.append("%s: fase %s ainda não marcada como passed" % (r, a))
        if f == "01":
            for campo in ["pedido", "publico", "acao_principal"]:
                if vazio(ctx.get(campo)):
                    erros.append("%s: contexto.%s vazio" % (r, campo))
            if vazio(ctx.get("escopo", {}).get("paginas")):
                erros.append("%s: contexto.escopo.paginas vazio" % r)
            for j, lac in enumerate(ctx.get("lacunas", [])):
                if lac.get("classe") not in CLASSES_LACUNA:
                    erros.append("%s: lacuna %d sem classe válida (%s)" % (r, j, ", ".join(CLASSES_LACUNA)))
                if vazio(lac.get("tratamento")):
                    erros.append("%s: lacuna %d sem tratamento registrado" % (r, j))
                if lac.get("classe") == "pergunta_ao_usuario":
                    avisos.append("%s: lacuna %d aguarda resposta do usuário (ORQ-021)" % (r, j))
            if vazio(proj.get("ambiente", {}).get("runtime")):
                erros.append("%s: ambiente.runtime não registrado" % r)
            exigir_triagem(ids=CON_CONTEXTO, rotulo=r + " · CON de contexto")
        elif f == "02":
            for v in VARIAVEIS_SITE:
                reg = proj["variaveis"].get(v, {})
                if vazio(reg.get("value")) or reg.get("revision", 0) < 1:
                    erros.append("%s: variável %s sem valor/revisão" % (r, v))
                elif vazio(reg.get("consequencia")):
                    avisos.append("%s: variável %s sem consequência na construção registrada" % (r, v))
            hips = proj.get("hipoteses", [])
            if proj.get("concepcao_permitida", True):
                if len(hips) < 2:
                    erros.append("%s: exploração interna (2.2) exige pequeno conjunto de hipóteses estruturais (≥2)" % r)
            for h in hips:
                faltam = [c for c in CAMPOS_HIPOTESE if vazio(h.get(c))]
                if faltam:
                    erros.append("%s: hipótese %s sem %s" % (r, h.get("id"), ", ".join(faltam)))
            con = proj.get("conceito", {})
            if vazio(con.get("escolhido")):
                erros.append("%s: conceito.escolhido vazio" % r)
            elif hips and con["escolhido"] not in [h.get("id") for h in hips]:
                erros.append("%s: conceito.escolhido não corresponde a uma hipótese registrada" % r)
            if vazio(con.get("criterios")) or vazio(con.get("justificativa")):
                erros.append("%s: conceito sem critérios/justificativa (CON-024)" % r)
            exigir_triagem(fams=FAMILIAS_POR_FASE["02"], rotulo=r)
        elif f == "03":
            exigir_triagem(fams=FAMILIAS_POR_FASE["03"], rotulo=r)
            ev = proj["fases"]["03"].get("evidencia", [])
            if vazio(ev):
                erros.append("%s: falta evidência da amostra renderizada (fases.03.evidencia)" % r)
            for caminho in ev:
                if not (raiz_de(g) / caminho).exists():
                    erros.append("%s: evidência inexistente: %s" % (r, caminho))
            for pid in ("TIP-041", "COR-040"):
                for e in por_cid.get(pid, []):
                    if e.get("status") == "not_applicable":
                        avisos.append("%s: %s marcado not_applicable; a amostra do sistema costuma ser obrigatória" % (r, pid))
        elif f == "04":
            exigir_triagem(fams=FAMILIAS_POR_FASE["04"], rotulo=r)
            checar_secoes(g, r, erros, avisos)
        elif f == "05":
            exigir_triagem(fams=FAMILIAS_POR_FASE["05"], rotulo=r)
            ex = proj.get("execucao", {})
            if vazio(ex.get("comando_build")) and vazio(ex.get("comando_dev")):
                erros.append("%s: execucao sem comando de build/dev registrado (ENG-036)" % r)
            ub = ex.get("ultimo_build") or {}
            if ub.get("ok") is not True or vazio(ub.get("evidencia")):
                erros.append("%s: execucao.ultimo_build sem execução bem-sucedida registrada com evidência" % r)
            nao_impl = [e.get("decision_id") for fam, i, e in decisoes
                        if fam != "VAL" and e.get("applies") is True and e.get("status") in ("decided", "pending")]
            if nao_impl:
                erros.append("%s: %d decisões aplicáveis ainda não implementadas: %s%s" % (
                    r, len(nao_impl), ", ".join(nao_impl[:12]), " …" if len(nao_impl) > 12 else ""))
        elif f == "06":
            exigir_triagem(rotulo=r + " · catálogo inteiro")
            checar_entrega(g, proj, decisoes, r, erros, avisos)
    if final:
        ent = g / "ENTREGA.md"
        if not ent.exists() or len(ler_texto(ent).strip()) < 400:
            erros.append("Final: .gwm/ENTREGA.md ausente ou incompleto (pacote final + ORQ-026)")
        else:
            txt = ler_texto(ent)
            if any(m in txt for m in ("<nome do projeto>", "r<n>", "<AAAA-MM-DD>")) or \
                    re.search(r"^\| G\d\d · [^|]+\|\s*\|", txt, re.M):
                erros.append("Final: .gwm/ENTREGA.md ainda tem campos do modelo sem preencher")
        pasta = proj.get("execucao", {}).get("pasta_publica")
        if vazio(pasta):
            erros.append("Final: execucao.pasta_publica não registrada; não há como varrer o conteúdo público")
        else:
            achados = varrer(raiz_de(g) / pasta)
            for a in achados[:40]:
                (erros if a[0] == "erro" else avisos).append("Conteúdo público: %s" % a[1])
    return erros, avisos


def raiz_de(g):
    return g.parent


def checar_secoes(g, r, erros, avisos):
    sec = ler_json(g / "secoes.json")
    pags = sec.get("paginas", [])
    if not pags:
        erros.append("%s: secoes.json sem páginas" % r)
        return
    ids_secoes = []
    for pag in pags:
        if vazio(pag.get("rota")):
            erros.append("%s: página sem rota" % r)
        if vazio(pag.get("secoes")):
            erros.append("%s: página %s sem seções" % (r, pag.get("rota")))
        for s in pag.get("secoes", []):
            sid = s.get("id") or "?"
            ids_secoes.append(sid)
            faltam = [c for c in CAMPOS_SECAO if vazio(s.get(c))]
            if faltam:
                erros.append("%s: ficha %s incompleta (2.4): %s" % (r, sid, ", ".join(faltam)))
            txt = json.dumps(s, ensure_ascii=False)
            m = MARCADORES_PROVISORIOS.search(txt)
            if m:
                erros.append("%s: ficha %s contém marcador provisório %r" % (r, sid, m.group(0)))
            for caminho in set(EXT_IMAGEM.findall(json.dumps(s.get("media"), ensure_ascii=False))):
                if caminho.startswith(("http://", "https://", "//")) or "/" not in caminho and "." not in caminho:
                    continue
                cand = [raiz_de(g) / caminho.lstrip("/")]
                if not any(c.exists() for c in cand):
                    avisos.append("%s: ficha %s cita mídia não encontrada a partir da raiz: %s" % (r, sid, caminho))
    ritmo = sec.get("mapa_de_ritmo", [])
    cobertos = {x.get("secao") for x in ritmo}
    for sid in ids_secoes:
        if sid not in cobertos:
            erros.append("%s: seção %s ausente do mapa de ritmo (2.6)" % (r, sid))
    for x in ritmo:
        faltam = [c for c in CAMPOS_RITMO if vazio(x.get(c))]
        if faltam:
            erros.append("%s: mapa de ritmo de %s sem %s" % (r, x.get("secao"), ", ".join(faltam)))
    for j in range(len(ritmo) - 2):
        a, b, c = ritmo[j:j + 3]
        if a.get("silhueta") and a.get("silhueta") == b.get("silhueta") == c.get("silhueta"):
            if not (a.get("repeticao_justificada") and b.get("repeticao_justificada") and c.get("repeticao_justificada")):
                avisos.append("%s: três seções consecutivas com a mesma silhueta (%s, %s, %s): abrir revisão "
                              "de composição (2.6) ou registrar repeticao_justificada" % (
                                  r, a.get("secao"), b.get("secao"), c.get("secao")))


def checar_entrega(g, proj, decisoes, r, erros, avisos):
    pend_ids = set()
    for p in proj.get("pendencias", []):
        for campo in ("elemento", "motivo", "efeito"):
            if vazio(p.get(campo)):
                erros.append("%s: pendência sem %s (Contrato de saída: elemento, motivo concreto e efeito)" % (r, campo))
        for d in p.get("decision_ids", []):
            pend_ids.add(d)
    for fam, i, e in decisoes:
        if e.get("applies") is True and e.get("status") != "verified":
            if e.get("decision_id") not in pend_ids:
                erros.append("%s: %s aplicável e não verificado (status %s) sem pendência real registrada" % (
                    r, e.get("decision_id"), e.get("status")))
    gates = ler_json(g / "gates.json")
    ids_gates = [gt.get("id") for gt in gates.get("gates", [])]
    esperados = {"G%02d" % i for i in range(1, 16)}
    if len(ids_gates) != len(esperados) or set(ids_gates) != esperados:
        erros.append("%s: gates deve conter exatamente G01 a G15, sem ausências ou duplicações" % r)
    for gt in gates.get("gates", []):
        st = gt.get("status")
        nome = "%s · %s" % (gt.get("id"), gt.get("nome"))
        if st not in STATUS_GATE or st == "pending":
            erros.append("%s: gate %s sem resultado" % (r, nome))
        elif st == "passed":
            if vazio(gt.get("evidencia")) or gt.get("metodo") not in METODOS:
                erros.append("%s: gate %s aprovado sem evidência e método" % (r, nome))
            for ref in gt.get("evidencia") or []:
                if not evidencia_local_existe(g, ref):
                    erros.append("%s: gate %s com evidência local inexistente ou não é arquivo: %r" % (r, nome, ref))
        elif st == "not_applicable" and vazio(gt.get("observacao")):
            erros.append("%s: gate %s not_applicable sem motivo" % (r, nome))
        elif st == "failed":
            if vazio(gt.get("pendencias")):
                erros.append("%s: gate %s reprovado sem pendência real descrita" % (r, nome))
            else:
                avisos.append("%s: gate %s não aprovado (failed), com pendência real registrada; "
                              "aceito no contrato, mas permanece sem aprovação de qualidade" % (r, nome))
    iss = ler_json(g / "issues.json").get("issues", [])
    for it in iss:
        st = it.get("status")
        if st not in STATUS_ISSUE:
            erros.append("%s: issue %s com status inválido" % (r, it.get("id")))
        if it.get("gravidade") not in GRAVIDADES:
            erros.append("%s: issue %s sem gravidade válida (%s)" % (r, it.get("id"), ", ".join(GRAVIDADES)))
        if st in ("aberta", "corrigida"):
            erros.append("%s: issue %s ainda %s (precisa ser verificada ou virar pendência real)" % (r, it.get("id"), st))
        if st == "pendencia_real" and it.get("gravidade") == "bloqueio":
            erros.append("%s: issue %s é bloqueio: a versão não pode ser concluída (VAL-034)" % (r, it.get("id")))
        for campo in ("element", "context", "expected", "observed", "impact", "owner", "correction", "recheck"):
            if vazio(it.get(campo)):
                erros.append("%s: issue %s sem campo %s (Relatório de divergência executável)" % (r, it.get("id"), campo))


# ------------------------------------------------------------- varredura

EXT_TEXTO = {".html", ".htm", ".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".astro",
             ".md", ".mdx", ".json", ".css", ".txt", ".xml", ".svg", ".webmanifest"}
IGNORAR = {"node_modules", ".git", ".gwm", ".next", ".cache", ".turbo"}


def varrer(pasta):
    achados = []
    pasta = Path(pasta)
    if not pasta.exists():
        return [("erro", "pasta pública inexistente: %s" % pasta)]
    if pasta.name == ".gwm":
        achados.append(("erro", "pasta interna .gwm usada como saída pública: %s" % pasta))
    for p in sorted(pasta.rglob("*")):
        if p.name == ".gwm":
            achados.append(("erro", "pasta interna .gwm no conteúdo público: %s" % p.relative_to(pasta)))
        if any(parte in IGNORAR for parte in p.parts) or not p.is_file() or p.suffix.lower() not in EXT_TEXTO:
            continue
        if p.stat().st_size > 3_000_000:
            continue
        try:
            linhas = p.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        rel = p.relative_to(pasta)
        minificado = any(len(l) > 2000 for l in linhas[:5])
        for n, l in enumerate(linhas, 1):
            for rx, nivel, rotulo in ((MARCADORES_FORTES, "erro", "texto provisório"),
                                      (MARCADORES_FRACOS, "aviso", "possível texto provisório"),
                                      (MARCADORES_INTERNOS, "erro", "termo interno de trabalho"),
                                      (ID_CATALOGO, "erro", "ID do catálogo")):
                for m in rx.finditer(l):
                    trecho = l[max(0, m.start() - 40): m.end() + 40].strip()
                    achados.append((nivel, "%s:%d %s %r em …%s…" % (rel, n, rotulo, m.group(0), trecho)))
                    if minificado:
                        break
    return achados


def cmd_scan(args):
    achados = varrer(Path(args.pasta))
    if not achados:
        print("Nenhum texto provisório, termo interno ou ID do catálogo encontrado em %s." % args.pasta)
        return 0
    for nivel, msg in achados:
        print("%s  %s" % ("ERRO " if nivel == "erro" else "AVISO", msg))
    return 1 if any(a[0] == "erro" for a in achados) else 0


# ------------------------------------------------------- contraste (WCAG 2.2)

def _cor(txt):
    t = txt.strip().lower()
    m = re.fullmatch(r"#([0-9a-f]{3,8})", t)
    if m:
        h = m.group(1)
        if len(h) in (3, 4):
            h = "".join(c * 2 for c in h)
        if len(h) not in (6, 8):
            raise SystemExit("Cor hexadecimal inválida: %s" % txt)
        r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
        a = int(h[6:8], 16) / 255.0 if len(h) == 8 else 1.0
        return (r, g, b, a)
    m = re.fullmatch(r"rgba?\(\s*([\d.]+)[\s,]+([\d.]+)[\s,]+([\d.]+)(?:\s*[,/]\s*([\d.]+%?))?\s*\)", t)
    if m:
        a = m.group(4)
        if a is None:
            alfa = 1.0
        elif a.endswith("%"):
            alfa = float(a[:-1]) / 100.0
        else:
            alfa = float(a)
        return (float(m.group(1)), float(m.group(2)), float(m.group(3)), alfa)
    raise SystemExit("Formato de cor não reconhecido: %s (use #rrggbb, #rrggbbaa, rgb() ou rgba())" % txt)


def _compor(frente, fundo):
    r1, g1, b1, a1 = frente
    r2, g2, b2, a2 = fundo
    if a2 < 1:
        raise SystemExit("O fundo tem transparência: informe a cor efetiva por baixo com --sobre (COR-020).")
    return (r1 * a1 + r2 * (1 - a1), g1 * a1 + g2 * (1 - a1), b1 * a1 + b2 * (1 - a1), 1.0)


def _luminancia(c):
    def canal(v):
        v = v / 255.0
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = c[:3]
    return 0.2126 * canal(r) + 0.7152 * canal(g) + 0.0722 * canal(b)


def razao_contraste(texto, fundo, sobre=None):
    f = _cor(fundo)
    if f[3] < 1:
        if not sobre:
            raise SystemExit("O fundo tem transparência: informe a cor efetiva por baixo com --sobre (COR-020).")
        f = _compor(f, _cor(sobre))
    t = _compor(_cor(texto), f)
    l1, l2 = sorted([_luminancia(t), _luminancia(f)], reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def cmd_contraste(args):
    r = razao_contraste(args.texto, args.fundo, args.sobre)
    truncada = int(r * 100) / 100.0
    print("Razão: %.4f:1 (exibida truncada: %.2f:1; nunca arredondar para aprovar)" % (r, truncada))
    for rotulo, minimo in (("texto normal (SC 1.4.3)", 4.5), ("texto grande pela definição da norma (SC 1.4.3)", 3.0),
                           ("componente/estado não textual (SC 1.4.11)", 3.0)):
        print("  %-48s mínimo %.1f:1 → %s" % (rotulo, minimo, "passa" if r >= minimo else "FALHA"))
    print("Texto grande segue a definição da WCAG (tamanho e peso), não o fato de ser título.")
    return 0


# ------------------------------------------------------------ integridade de mídia

EXT_MIDIA = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".avif", ".svg", ".ico", ".mp4", ".webm", ".mov",
             ".woff", ".woff2", ".ttf", ".otf", ".pdf"}


def inspecionar_midia(p):
    """Devolve (formato_detectado, largura, altura, problema_ou_None)."""
    dados = Path(p).read_bytes()
    if not dados:
        return ("vazio", None, None, "arquivo vazio")
    cab = dados[:64]
    texto_ini = dados[:512].lstrip().lower()
    if texto_ini.startswith(b"<!doctype html") or texto_ini.startswith(b"<html"):
        return ("html", None, None, "o arquivo é HTML, não mídia (VAL-008)")
    try:
        if cab.startswith(b"\x89PNG\r\n\x1a\n"):
            return ("png", int.from_bytes(dados[16:20], "big"), int.from_bytes(dados[20:24], "big"), None)
        if cab[:6] in (b"GIF87a", b"GIF89a"):
            return ("gif", int.from_bytes(dados[6:8], "little"), int.from_bytes(dados[8:10], "little"), None)
        if cab.startswith(b"\xff\xd8"):
            i = 2
            while i < len(dados) - 9:
                if dados[i] != 0xFF:
                    i += 1
                    continue
                marca = dados[i + 1]
                if marca in (0xD8, 0x01) or 0xD0 <= marca <= 0xD7:
                    i += 2
                    continue
                tam = int.from_bytes(dados[i + 2:i + 4], "big")
                if 0xC0 <= marca <= 0xCF and marca not in (0xC4, 0xC8, 0xCC):
                    return ("jpeg", int.from_bytes(dados[i + 7:i + 9], "big"), int.from_bytes(dados[i + 5:i + 7], "big"), None)
                i += 2 + tam
            return ("jpeg", None, None, "JPEG sem cabeçalho de quadro legível")
        if cab[:4] == b"RIFF" and cab[8:12] == b"WEBP":
            tipo = cab[12:16]
            if tipo == b"VP8 ":
                return ("webp", int.from_bytes(dados[26:28], "little") & 0x3FFF,
                        int.from_bytes(dados[28:30], "little") & 0x3FFF, None)
            if tipo == b"VP8L":
                b = dados[21:25]
                w = 1 + (((b[1] & 0x3F) << 8) | b[0])
                h = 1 + (((b[3] & 0xF) << 10) | (b[2] << 2) | ((b[1] & 0xC0) >> 6))
                return ("webp", w, h, None)
            if tipo == b"VP8X":
                return ("webp", 1 + int.from_bytes(dados[24:27], "little"), 1 + int.from_bytes(dados[27:30], "little"), None)
            return ("webp", None, None, "WebP com bloco desconhecido")
        if cab[4:8] == b"ftyp":
            marca = cab[8:12]
            if marca in (b"avif", b"avis"):
                j = dados.find(b"ispe")
                if j > 0:
                    return ("avif", int.from_bytes(dados[j + 8:j + 12], "big"), int.from_bytes(dados[j + 12:j + 16], "big"), None)
                return ("avif", None, None, None)
            return ("mp4/mov", None, None, None)
        if cab.startswith(b"\x1a\x45\xdf\xa3"):
            return ("webm", None, None, None)
        if cab.startswith(b"wOF2"):
            return ("woff2", None, None, None)
        if cab.startswith(b"wOFF"):
            return ("woff", None, None, None)
        if cab[:4] in (b"\x00\x01\x00\x00", b"true"):
            return ("ttf", None, None, None)
        if cab.startswith(b"OTTO"):
            return ("otf", None, None, None)
        if cab.startswith(b"%PDF"):
            return ("pdf", None, None, None)
        if cab[:4] == b"\x00\x00\x01\x00":
            return ("ico", None, None, None)
        txt = dados[:4096].decode("utf-8", errors="ignore")
        if "<svg" in txt:
            m = re.search(r"<svg\b[^>]*>", txt, re.S)
            tag = m.group(0) if m else ""
            vb = re.search(r'viewBox\s*=\s*["\']\s*[-\d.]+[\s,]+[-\d.]+[\s,]+([\d.]+)[\s,]+([\d.]+)', tag)
            w = re.search(r'\bwidth\s*=\s*["\']([\d.]+)', tag)
            h = re.search(r'\bheight\s*=\s*["\']([\d.]+)', tag)
            if vb:
                return ("svg", float(vb.group(1)), float(vb.group(2)), None)
            if w and h:
                return ("svg", float(w.group(1)), float(h.group(1)), None)
            return ("svg", None, None, "SVG sem viewBox nem largura/altura (MID-031)")
    except (IndexError, ValueError):
        return ("?", None, None, "cabeçalho corrompido")
    return ("?", None, None, "formato não reconhecido")


COMPATIVEL = {".png": "png", ".gif": "gif", ".jpg": "jpeg", ".jpeg": "jpeg", ".webp": "webp", ".avif": "avif",
              ".svg": "svg", ".mp4": "mp4/mov", ".mov": "mp4/mov", ".webm": "webm", ".woff2": "woff2",
              ".woff": "woff", ".ttf": "ttf", ".otf": "otf", ".pdf": "pdf", ".ico": "ico"}


def cmd_midia(args):
    arquivos = []
    for alvo in args.alvos:
        p = Path(alvo)
        if p.is_dir():
            arquivos += [x for x in sorted(p.rglob("*")) if x.is_file() and x.suffix.lower() in EXT_MIDIA
                         and not any(parte in IGNORAR for parte in x.parts)]
        elif p.is_file():
            arquivos.append(p)
        else:
            print("ERRO   inexistente: %s" % alvo)
    erros = 0
    for p in arquivos:
        fmt, w, h, prob = inspecionar_midia(p)
        esperado = COMPATIVEL.get(p.suffix.lower())
        dim = ("%gx%g" % (w, h)) if w and h else "-"
        nivel = "OK   "
        msgs = []
        if prob:
            nivel = "ERRO " if fmt in ("vazio", "html", "?") or "corrompido" in prob else "AVISO"
            msgs.append(prob)
        if esperado and fmt not in (esperado, "?", "vazio", "html"):
            nivel = "AVISO" if nivel == "OK   " else nivel
            msgs.append("extensão %s mas conteúdo %s" % (p.suffix, fmt))
        if w is not None and h is not None and (w <= 0 or h <= 0):
            nivel = "ERRO "
            msgs.append("dimensão inválida")
        if nivel.startswith("ERRO"):
            erros += 1
        print("%s %-60s %-8s %-11s %8.1f KB %s" % (nivel, str(p), fmt, dim, p.stat().st_size / 1024.0, "; ".join(msgs)))
    print("%d arquivo(s), %d com erro." % (len(arquivos), erros))
    return 1 if erros else 0


# ----------------------------------------------------------------- comandos

def cmd_check(args):
    g = exigir_gwm(args)
    erros, avisos = checar(g, fase=args.fase, final=args.final)
    alvo = "final · integridade do contrato" if args.final else ("fase %s · %s" % (args.fase, NOME_FASE[args.fase]) if args.fase else "contrato")
    for a in avisos:
        print("AVISO  %s" % a)
    for e in erros:
        print("ERRO   %s" % e)
    if args.fase:
        print("Condição do catálogo para avançar: %s" % CONDICAO_FASE[args.fase])
    if args.final:
        print("Regra de conclusão: cada escolha ativa resolvida, implementada e verificada na medida da sua função.")
        gates = ler_json(g / "gates.json").get("gates", [])
        estados = ("passed", "not_applicable", "failed", "pending")
        contagem = {st: sum(gt.get("status") == st for gt in gates) for st in estados}
        print("Gates (estados registrados): " + " · ".join("%s=%d" % (st, contagem[st]) for st in estados) + ".")
        todos_aprovados = (len(gates) == 15 and contagem["passed"] == 15 and
                           {gt.get("id") for gt in gates} == {"G%02d" % i for i in range(1, 16)})
        print("Todos os 15 gates registrados como aprovados (passed): %s." % ("sim" if todos_aprovados else "não"))
    print("Resultado (%s): %s · %d erro(s), %d aviso(s)." % (
        alvo, "OK" if not erros else "BLOQUEADO", len(erros), len(avisos)))
    return 0 if not erros else 1


def cmd_na(args):
    g = exigir_gwm(args)
    if vazio(args.motivo):
        raise SystemExit("--motivo é obrigatório: not_applicable exige motivo.")
    alterados = []
    for alvo in args.ids:
        fam = familia_de(alvo.upper()) if re.fullmatch(r"[A-Za-z]{3}-\d{3}", alvo) else None
        arquivos = [g / "decisoes" / ("%s.json" % fam)] if fam else [g / "decisoes" / ("%s.json" % f) for f in FAMILIAS + ["REV"]]
        achou = False
        for p in arquivos:
            if not p.exists():
                continue
            dados = ler_json(p)
            mudou = False
            for e in dados["decisoes"]:
                if e.get("catalog_id") == alvo.upper() or e.get("decision_id") == alvo:
                    if e.get("status") not in ("pending", "not_applicable", "decided", "blocked") and not args.forcar:
                        print("Ignorado %s: status %s (use --forcar para rebaixar decisão implementada/verificada)" % (
                            e.get("decision_id"), e.get("status")))
                        achou = True
                        continue
                    e["applies"] = False
                    e["status"] = "not_applicable"
                    e["decision_note"] = args.motivo
                    e["revision"] = max(1, int(e.get("revision") or 0))
                    if args.owner:
                        e["owner"] = args.owner
                    mudou = achou = True
                    alterados.append(e.get("decision_id"))
            if mudou:
                gravar_json(p, dados)
        if not achou:
            print("Não encontrado: %s" % alvo)
    print("not_applicable: %s" % (", ".join(alterados) if alterados else "nenhum"))


def selecionar(g, alvo):
    """Aceita decision_id, lista separada por vírgulas ou seletor FAMÍLIA:status (ex.: TIP:implemented)."""
    m = re.fullmatch(r"([A-Za-z]{3}|\*):(\w+)", alvo)
    if m:
        fam, st = m.group(1).upper(), m.group(2)
        if st not in STATUS:
            raise SystemExit("Status desconhecido no seletor: %s" % st)
        return [e.get("decision_id") for f, i, e in carregar_decisoes(g)
                if (fam == "*" or f == fam) and e.get("status") == st]
    return [x.strip() for x in alvo.split(",") if x.strip()]


def cmd_status(args):
    g = exigir_gwm(args)
    novo = args.novo
    if novo not in ("decided", "implemented", "verified", "blocked"):
        raise SystemExit("Use decided, implemented, verified ou blocked (para not_applicable use `na`).")
    if novo == "verified" and (":" in args.decision_id or "," in args.decision_id):
        raise SystemExit("verified aceita uma decisão por chamada, com evidência específica; seletores e lotes não comprovam cada item.")
    if novo == "verified" and (not args.evidencia or args.metodo not in METODOS):
        raise SystemExit("verified exige --evidencia e --metodo (%s)." % "|".join(METODOS))
    if novo == "verified" and args.sem_arquivo:
        raise SystemExit("verified exige arquivo local de evidência; --sem-arquivo não comprova verificação.")
    for x in args.evidencia or []:
        if novo == "verified" and not evidencia_local_existe(g, x):
            raise SystemExit("Evidência local não encontrada ou não é arquivo: %s" % x)
        caminho = re.sub(r":\d+(?:-\d+)?$", "", x.split("#", 1)[0])
        if not (raiz(args) / caminho).exists() and not re.match(r"^[a-z]+://", x) and not args.sem_arquivo:
            raise SystemExit("Evidência não encontrada: %s (use --sem-arquivo para registrar teste descrito)" % x)
    alvos = selecionar(g, args.decision_id)
    if not alvos:
        raise SystemExit("Nenhuma decisão selecionada por %s." % args.decision_id)
    idx = indice_revisoes(g)
    pendentes = {}
    for did in alvos:
        p, dados, i = localizar(g, did)
        if p is None:
            raise SystemExit("decision_id não encontrado: %s" % did)
        dados = pendentes.get(p, dados)
        e = next(x for x in dados["decisoes"] if x.get("decision_id") == did)
        if novo in ("implemented", "verified") and e.get("applies") is not True:
            raise SystemExit("%s não está decidido com applies:true; complete o registro antes." % did)
        if novo == "verified":
            deps = []
            for d in e.get("depends_on") or []:
                dep = d.get("decision_id")
                if dep not in idx:
                    raise SystemExit("%s: dependência inexistente %s" % (did, dep))
                if d.get("revision") != idx[dep]:
                    raise SystemExit("%s: dependência %s mudou (consumida r%s, vigente r%s). Revalide a decisão e "
                                     "atualize depends_on antes de verificar." % (did, dep, d.get("revision"), idx[dep]))
                deps.append({"decision_id": dep, "revision": idx[dep]})
            e["verified_against"] = {"self_revision": e.get("revision"), "dependencies": deps,
                                     "method": args.metodo, "date": agora()}
        if args.evidencia:
            ev = e.setdefault("evidence", [])
            for x in args.evidencia:
                ev.append(x if novo != "verified" else {"ref": x, "method": args.metodo, "date": agora()})
        if args.nota:
            e["decision_note"] = args.nota
        e["status"] = novo
        pendentes[p] = dados
    for p, dados in pendentes.items():
        gravar_json(p, dados)
    if len(alvos) == 1:
        print("%s → %s" % (alvos[0], novo))
    else:
        print("%d decisões → %s: %s%s" % (len(alvos), novo, ", ".join(alvos[:15]), " …" if len(alvos) > 15 else ""))


def consumidores(g, alvo):
    out = []
    for fam, i, e in carregar_decisoes(g):
        for d in e.get("depends_on") or []:
            if isinstance(d, dict) and d.get("decision_id") == alvo:
                out.append((e.get("decision_id"), d.get("revision"), e.get("status"), e.get("owner")))
    return out


def cmd_impacto(args):
    g = exigir_gwm(args)
    vistos, fila, nivel = set(), [args.decision_id], 0
    while fila:
        prox = []
        for alvo in fila:
            for did, rev, st, dono in consumidores(g, alvo):
                if did in vistos:
                    continue
                vistos.add(did)
                print("%s%s (consome %s r%s · status %s · %s)" % ("  " * nivel, did, alvo, rev, st, dono))
                prox.append(did)
        fila, nivel = prox, nivel + 1
    if not vistos:
        print("Nenhum consumidor registrado de %s." % args.decision_id)


def cmd_revisar(args):
    g = exigir_gwm(args)
    if vazio(args.motivo):
        raise SystemExit("--motivo é obrigatório (ORQ-010: motivo, campos alterados, dependências afetadas).")
    proj = ler_json(g / "projeto.json")
    if args.decision_id in proj.get("variaveis", {}):
        reg = proj["variaveis"][args.decision_id]
        reg["revision"] = int(reg.get("revision") or 0) + 1
        nova = reg["revision"]
    else:
        p, dados, i = localizar(g, args.decision_id)
        if p is None:
            raise SystemExit("decision_id não encontrado: %s" % args.decision_id)
        e = dados["decisoes"][i]
        e["revision"] = int(e.get("revision") or 0) + 1
        nova = e["revision"]
        if e.get("status") in ("implemented", "verified"):
            e["status"] = "decided"
        e.setdefault("historico", []).append({"revision": nova, "motivo": args.motivo, "data": agora()})
        gravar_json(p, dados)
    proj["revisao_contrato"] = int(proj.get("revisao_contrato") or 1) + 1
    proj.setdefault("historico", []).append({"data": agora(), "evento": "revisao", "decision_id": args.decision_id,
                                             "revision": nova, "motivo": args.motivo,
                                             "revisao_contrato": proj["revisao_contrato"]})
    gravar_json(g / "projeto.json", proj)
    print("%s agora em r%d; contrato em r%d. Consumidores a revalidar:" % (args.decision_id, nova, proj["revisao_contrato"]))
    cmd_impacto(args)


def cmd_fase(args):
    g = exigir_gwm(args)
    proj = ler_json(g / "projeto.json")
    f = args.fase
    if args.evidencia:
        proj["fases"][f]["evidencia"] = list(dict.fromkeys(proj["fases"][f].get("evidencia", []) + args.evidencia))
        gravar_json(g / "projeto.json", proj)
    if args.resultado == "passed":
        erros, avisos = checar(g, fase=f)
        if erros:
            for e in erros:
                print("ERRO   %s" % e)
            raise SystemExit("Fase %s não pode avançar: %d erro(s). Condição: %s" % (f, len(erros), CONDICAO_FASE[f]))
        for a in avisos:
            print("AVISO  %s" % a)
    proj = ler_json(g / "projeto.json")
    proj["fases"][f]["status"] = args.resultado
    proj["fases"][f]["data"] = agora()
    if args.resultado == "passed":
        proj["revisao_contrato"] = int(proj.get("revisao_contrato") or 1) + 1
        seguinte = "%02d" % (int(f) + 1)
        if seguinte in NOME_FASE:
            proj["fase_atual"] = seguinte
    proj.setdefault("historico", []).append({"data": agora(), "evento": "fase %s %s" % (f, args.resultado),
                                             "revisao_contrato": proj["revisao_contrato"]})
    gravar_json(g / "projeto.json", proj)
    print("Fase %s (%s): %s. Contrato em r%s." % (f, NOME_FASE[f], args.resultado, proj["revisao_contrato"]))


def cmd_gate(args):
    g = exigir_gwm(args)
    dados = ler_json(g / "gates.json")
    gid = args.gate.upper()
    for gt in dados["gates"]:
        if gt["id"] == gid:
            if args.resultado == "passed" and (not args.evidencia or args.metodo not in METODOS):
                raise SystemExit("Aprovar gate exige --evidencia e --metodo (%s)." % "|".join(METODOS))
            if args.resultado == "passed":
                for ref in args.evidencia:
                    if not evidencia_local_existe(g, ref):
                        raise SystemExit("Evidência local não encontrada ou não é arquivo: %s" % ref)
            if args.resultado in ("not_applicable",) and vazio(args.obs):
                raise SystemExit("not_applicable exige --obs com o motivo.")
            if args.resultado == "failed" and vazio(args.pendencia):
                raise SystemExit("failed exige --pendencia (elemento, motivo e efeito).")
            gt["status"] = args.resultado
            if args.metodo:
                gt["metodo"] = args.metodo
            if args.evidencia:
                gt["evidencia"] = list(dict.fromkeys(gt.get("evidencia", []) + args.evidencia))
            if args.obs:
                gt["observacao"] = args.obs
            if args.pendencia:
                gt.setdefault("pendencias", []).append(args.pendencia)
            gt["data"] = agora()
            gravar_json(g / "gates.json", dados)
            print("%s · %s → %s" % (gid, gt["nome"], args.resultado))
            return
    raise SystemExit("Gate inexistente: %s" % gid)


CAMPOS_ISSUE = ("element", "context", "expected", "observed", "impact", "owner", "parameter_ids",
                "correction", "recheck", "gravidade")


def cmd_issue(args):
    g = exigir_gwm(args)
    p = g / "issues.json"
    dados = ler_json(p)
    lista = dados.setdefault("issues", [])
    if args.acao == "nova":
        bruto = sys.stdin.read() if args.dados in (None, "-") else args.dados
        try:
            novas = json.loads(bruto)
        except json.JSONDecodeError as e:
            raise SystemExit("JSON inválido: %s" % e)
        if isinstance(novas, dict):
            novas = [novas]
        criadas = []
        for it in novas:
            faltam = [c for c in CAMPOS_ISSUE if vazio(it.get(c))]
            if faltam:
                raise SystemExit("Issue sem %s (Relatório de divergência executável + gravidade)." % ", ".join(faltam))
            if it.get("gravidade") not in GRAVIDADES:
                raise SystemExit("gravidade deve ser %s (VAL-034)." % ", ".join(GRAVIDADES))
            if not isinstance(it.get("context"), dict) or any(vazio(it["context"].get(k)) for k in ("route", "viewport", "state")):
                raise SystemExit("context precisa de route, viewport e state.")
            if vazio(it.get("id")):
                it["id"] = "I-%03d" % (len(lista) + 1)
            if any(x.get("id") == it["id"] for x in lista):
                raise SystemExit("id de issue repetido: %s" % it["id"])
            it.setdefault("status", "aberta")
            it.setdefault("evidencia", [])
            it["criada_em"] = agora()
            it.setdefault("historico", []).append({"data": agora(), "status": it["status"]})
            lista.append(it)
            criadas.append(it["id"])
        gravar_json(p, dados)
        print("Issues criadas: %s" % ", ".join(criadas))
        return 0
    if args.acao == "status":
        if not args.id or args.status not in STATUS_ISSUE:
            raise SystemExit("Use: gwm issue status <id> <%s> [--evidencia ...] [--nota ...]" % "|".join(STATUS_ISSUE))
        for it in lista:
            if it.get("id") == args.id:
                if args.status in ("corrigida", "verificada") and not args.evidencia:
                    raise SystemExit("%s exige --evidencia (a correção reapresenta o estado afetado)." % args.status)
                if args.status == "pendencia_real" and vazio(args.nota):
                    raise SystemExit("pendencia_real exige --nota com motivo concreto e efeito no escopo.")
                it["status"] = args.status
                if args.evidencia:
                    it["evidencia"] = list(dict.fromkeys(it.get("evidencia", []) + args.evidencia))
                it.setdefault("historico", []).append({"data": agora(), "status": args.status,
                                                       "nota": args.nota, "evidencia": args.evidencia or []})
                gravar_json(p, dados)
                print("%s → %s" % (args.id, args.status))
                return 0
        raise SystemExit("Issue não encontrada: %s" % args.id)
    for it in lista:
        print("%s [%s/%s] %s · %s → %s" % (it.get("id"), it.get("gravidade"), it.get("status"), it.get("element"),
                                          it.get("owner"), (it.get("correction") or "")[:90]))
    return 0


def cmd_delegacao(args):
    g = exigir_gwm(args)
    cat = Catalogo()
    proj = ler_json(g / "projeto.json")
    ids = []
    familias = []
    perfil = perfil_projeto(proj)
    ativos = carregar_decisoes(g)
    for f in (args.familias or "").split(","):
        f = f.strip().upper()
        if f:
            if f not in FAMILIAS:
                raise SystemExit("Família desconhecida: %s" % f)
            familias.append(f)
            ids += cat.ids_familia(f) if perfil == "completo" else [e["catalog_id"] for fam, _, e in ativos if fam == f]
    for x in (args.ids or "").split(","):
        x = x.strip().upper()
        if x:
            if x not in cat.params and x not in cat.rev:
                raise SystemExit("ID desconhecido: %s" % x)
            ids.append(x)
    ids = list(dict.fromkeys(ids))
    familias = sorted(set(familias) | {familia_de(i) for i in ids})
    existentes = sorted((g / "delegacoes").glob("*.json"))
    n = len(existentes) + 1
    nome = "%02d-fase%s-%s.json" % (n, args.fase, args.papel.replace("gwm-", ""))
    contrato = {
        "delegation_contract": {
            "role": args.papel,
            "objective": args.objetivo,
            "project_revision": proj.get("revisao_contrato"),
            "phase": args.fase,
            "parameter_ids": ids,
            "catalog_families": familias,
            "input_artifacts": [".gwm/projeto.json", ".gwm/secoes.json"] + [
                ".gwm/decisoes/%s.json" % f for f in familias],
            "dependencies": [],
            "allowed_decisions": familias,
            "output_artifacts": [],
            "required_states": proj.get("viewports", []),
            "acceptance": [CONDICAO_FASE[args.fase]],
            "integration_notes": [],
        },
        "skill_dir": str(SKILL_DIR),
        "papel_arquivo": str(SKILL_DIR / "papeis" / (args.papel.replace("gwm-", "") + ".md")),
        "criado_em": agora(),
    }
    gravar_json(g / "delegacoes" / nome, contrato)
    print(".gwm/delegacoes/%s" % nome)
    print("Complete dependencies, output_artifacts e integration_notes antes de acionar o agente.")


def cmd_painel(args):
    g = exigir_gwm(args)
    proj = ler_json(g / "projeto.json")
    decisoes = carregar_decisoes(g)
    print("Projeto: %s · fase atual %s · contrato r%s" % (
        proj.get("contexto", {}).get("negocio_ou_produto") or raiz(args).name,
        proj.get("fase_atual"), proj.get("revisao_contrato")))
    print("Perfil: %s · decisões registradas: %d (catálogo disponível: 568 + 75)" % (perfil_projeto(proj), len(decisoes)))
    print("\nFases: " + "  ".join("%s %s" % (f, proj["fases"][f]["status"]) for f in NOME_FASE))
    print("\n%-5s %4s %7s %7s %11s %8s %7s %5s" % ("fam", "total", "pending", "decided", "implemented",
                                                  "verified", "blocked", "n/a"))
    for fam in FAMILIAS + ["REV"]:
        regs = [e for f, i, e in decisoes if f == fam]
        if not regs and fam == "REV":
            continue
        c = {s: sum(1 for e in regs if e.get("status") == s) for s in STATUS}
        print("%-5s %4d %7d %7d %11d %8d %7d %5d" % (fam, len(regs), c["pending"], c["decided"], c["implemented"],
                                                     c["verified"], c["blocked"], c["not_applicable"]))
    idx = indice_revisoes(g, decisoes)
    desat = []
    for f, i, e in decisoes:
        for d in e.get("depends_on") or []:
            if isinstance(d, dict) and d.get("decision_id") in idx and (d.get("revision") or 0) < idx[d["decision_id"]]:
                desat.append(e.get("decision_id"))
    print("\nDependências desatualizadas: %s" % (", ".join(sorted(set(desat))) or "nenhuma"))
    gates = ler_json(g / "gates.json").get("gates", [])
    print("Gates: " + "  ".join("%s:%s" % (x["id"], x["status"]) for x in gates))
    iss = ler_json(g / "issues.json").get("issues", [])
    abertas = [x for x in iss if x.get("status") in ("aberta", "corrigida")]
    print("Issues: %d total · %d em aberto (%s)" % (len(iss), len(abertas), ", ".join(
        "%s/%s" % (x.get("id"), x.get("gravidade")) for x in abertas[:10])))
    print("Pendências reais: %d" % len(proj.get("pendencias", [])))


def main(argv=None):
    ap = argparse.ArgumentParser(prog="gwm.py", description="Ferramenta do God Website Mode.")
    ap.add_argument("--raiz", help="raiz do projeto (padrão: diretório atual)")
    sub = ap.add_subparsers(dest="cmd")

    s = sub.add_parser("verify", help="confere integridade e contagem dos catálogos")
    s.set_defaults(fn=cmd_verify)
    s = sub.add_parser("init", help="cria ou completa .gwm/ sem sobrescrever nada")
    s.add_argument("--perfil", choices=PERFIS, help="novos projetos: enxuto (padrão); completo mantém 568 registros")
    s.set_defaults(fn=cmd_init)
    s = sub.add_parser("triagem", help="perfil enxuto: motivo por família e IDs que precisam de decisão individual")
    s.add_argument("familia", type=str.upper, choices=FAMILIAS)
    s.add_argument("--ids", help="IDs separados por vírgulas; omita quando o contrato/artefato já resolve a família")
    s.add_argument("--motivo", required=True)
    s.set_defaults(fn=cmd_triagem)
    s = sub.add_parser("show", help="imprime trechos exatos do catálogo")
    s.add_argument("alvo", nargs="+")
    s.set_defaults(fn=cmd_show)
    s = sub.add_parser("ids", help="lista compacta de IDs para triagem")
    s.add_argument("alvo", nargs="+")
    s.set_defaults(fn=cmd_ids)
    s = sub.add_parser("na", help="marca parâmetros como not_applicable com motivo")
    s.add_argument("ids", nargs="+")
    s.add_argument("--motivo", required=True)
    s.add_argument("--owner")
    s.add_argument("--forcar", action="store_true")
    s.set_defaults(fn=cmd_na)
    s = sub.add_parser("status", help="muda status de uma decisão (implemented/verified...) com evidência")
    s.add_argument("decision_id")
    s.add_argument("novo")
    s.add_argument("--evidencia", nargs="*")
    s.add_argument("--metodo", choices=METODOS)
    s.add_argument("--nota")
    s.add_argument("--sem-arquivo", action="store_true", dest="sem_arquivo")
    s.set_defaults(fn=cmd_status)
    s = sub.add_parser("revisar", help="nova revisão de uma decisão; lista consumidores a revalidar")
    s.add_argument("decision_id")
    s.add_argument("--motivo", required=True)
    s.set_defaults(fn=cmd_revisar)
    s = sub.add_parser("impacto", help="consumidores (transitivos) de uma decisão")
    s.add_argument("decision_id")
    s.set_defaults(fn=cmd_impacto)
    s = sub.add_parser("delegacao", help="gera um delegation_contract em .gwm/delegacoes/")
    s.add_argument("--papel", required=True, choices=sorted("gwm-" + p.stem for p in (SKILL_DIR / "papeis").glob("*.md")))
    s.add_argument("--fase", required=True, choices=list(NOME_FASE))
    s.add_argument("--familias")
    s.add_argument("--ids")
    s.add_argument("--objetivo", required=True)
    s.set_defaults(fn=cmd_delegacao)
    s = sub.add_parser("check", help="valida o contrato; --fase NN ou --final")
    s.add_argument("--fase", choices=list(NOME_FASE))
    s.add_argument("--final", action="store_true")
    s.set_defaults(fn=cmd_check)
    s = sub.add_parser("fase", help="registra resultado de uma fase (passed só se check passar)")
    s.add_argument("fase", choices=list(NOME_FASE))
    s.add_argument("resultado", choices=["pending", "passed", "blocked"])
    s.add_argument("--evidencia", nargs="*")
    s.set_defaults(fn=cmd_fase)
    s = sub.add_parser("gate", help="registra resultado de um gate G01–G15")
    s.add_argument("gate")
    s.add_argument("resultado", choices=STATUS_GATE)
    s.add_argument("--evidencia", nargs="*")
    s.add_argument("--metodo", choices=METODOS)
    s.add_argument("--obs")
    s.add_argument("--pendencia")
    s.set_defaults(fn=cmd_gate)
    s = sub.add_parser("issue", help="divergências: lista | nova '<json>' | status <id> <status>")
    s.add_argument("acao", choices=["lista", "nova", "status"])
    s.add_argument("id", nargs="?", help="id da issue (status)")
    s.add_argument("status", nargs="?", help="novo status (status)")
    s.add_argument("--dados", help="JSON da issue ou lista de issues; '-' lê da entrada padrão (nova)")
    s.add_argument("--evidencia", nargs="*")
    s.add_argument("--nota")
    s.set_defaults(fn=cmd_issue)
    s = sub.add_parser("painel", help="resumo do estado do contrato")
    s.set_defaults(fn=cmd_painel)
    s = sub.add_parser("scan", help="procura texto provisório, termos internos e IDs no conteúdo público")
    s.add_argument("pasta")
    s.set_defaults(fn=cmd_scan)
    s = sub.add_parser("contraste", help="razão de contraste WCAG entre texto e fundo (sem arredondar)")
    s.add_argument("texto")
    s.add_argument("fundo")
    s.add_argument("--sobre", help="cor efetiva por baixo de um fundo translúcido")
    s.set_defaults(fn=cmd_contraste)
    s = sub.add_parser("midia", help="integridade, formato e dimensões de arquivos de mídia e fontes")
    s.add_argument("alvos", nargs="+")
    s.set_defaults(fn=cmd_midia)

    args = ap.parse_args(argv)
    if not getattr(args, "fn", None):
        ap.print_help()
        return 0
    r = args.fn(args)
    return r if isinstance(r, int) else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        try:
            sys.stdout.close()
        except Exception:
            pass
        sys.exit(0)
