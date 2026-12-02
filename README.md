<p align="center">
  <img src="assets/icon.png" alt="God Website Mode" width="200">
</p>

<h1 align="center">God Website Mode</h1>

<p align="center"><strong>Criação original de websites com agentes de IA, seguindo à risca o catálogo paramétrico God Website Mod.</strong></p>

O God Website Mode transforma um briefing em decisões concretas de conteúdo, design, implementação e validação, em vez de aplicar uma estética pronta a todo projeto. Funciona no **Claude Code** e no **Codex** com a mesma skill: um orquestrador conduz seis fases e delega a três agentes especializados. Cada decisão fica registrada num contrato versionado, e nada é declarado pronto sem evidência no site renderizado.

## O que está incluído

- **Catálogos originais, intactos:** 568 parâmetros mestres em 17 famílias e 75 definições complementares (35 mecanismos e 40 especializações), 643 no total. O SHA-256 de cada arquivo está em `references/CHECKSUMS.sha256` e é conferido na instalação e no início de cada projeto.
- **Skill orquestradora** (`SKILL.md`): as fases 01 a 06 da "Ordem de resolução", com a condição de avanço de cada uma.
- **Três agentes** gerados a partir de uma fonte única (`papeis/`), cada um acumulando papéis da tabela de roteamento do catálogo:

| Agente | Papéis do catálogo | Famílias |
| --- | --- | --- |
| `gwm-diretor-criativo` | Estrategista de conteúdo e narrativa · Diretor de arte / compositor · Especialista em tipografia · Especialista em cor e acabamento · Produtor de mídia e dados demonstrativos | CON (concepção), NAR, CPY, ART, COM, TIP, COR, SUP, MID, DEM |
| `gwm-construtor` | Arquiteto de componentes · Especialista em interação · Integrador / construtor | CTL, CMP, RSP, MOT, ENG |
| `gwm-revisor` | Revisor de qualidade | VAL, gates G01–G15, diagnóstico de resultado genérico |

  O orquestrador (a própria skill, na sessão principal) é o **Orquestrador / diretor do projeto**: CON de contexto, ORQ e gates finais.
- **`scripts/gwm.py`** (Python, só biblioteca padrão): consulta o catálogo pelo texto exato, cria e valida o contrato `.gwm/` e bloqueia cada fase até sua condição ser cumprida.
- **`scripts/capture.mjs`** (Node + Playwright, opcional): capturas por rota, viewport e seção, com relatório de assets quebrados, overflow, fontes carregadas, links vazios e texto provisório visível.

## Instalação

Requisitos: `python3` (3.8+). Para capturas automáticas: Node 18+ e Playwright (`npm i -D playwright && npx playwright install chromium`), ou o navegador/MCP que o seu ambiente já tiver.

No Codex, o sandbox padrão (`workspace-write`) não tem rede. Para instalar pacotes, baixar fontes e abrir o navegador, aprove as execuções quando ele pedir ou habilite a rede no `~/.codex/config.toml`:

```toml
[sandbox_workspace_write]
network_access = true
```

### Claude Code: como plugin (recomendado)

```text
/plugin marketplace add joseomagodoads-bot/God-Website-Mod
/plugin install god-website-mode@god-website-mode
```

A skill aparece como `/god-website-mode:god-website-mode` e os agentes como `god-website-mode:gwm-diretor-criativo`, `god-website-mode:gwm-construtor` e `god-website-mode:gwm-revisor`.

### Claude Code e Codex: pelo instalador

```bash
git clone https://github.com/joseomagodoads-bot/God-Website-Mod.git && cd God-Website-Mod
./install.sh                     # Claude Code + Codex, para o seu usuário
./install.sh --codex             # só Codex
./install.sh --claude            # só Claude Code
./install.sh --projeto ~/meu-site   # dentro de um projeto (vai junto com o repositório dele)
./install.sh --desinstalar
```

| Runtime | Skill | Agentes |
| --- | --- | --- |
| Claude Code (usuário) | `~/.claude/skills/god-website-mode/` | `~/.claude/agents/gwm-*.md` |
| Claude Code (projeto) | `.claude/skills/god-website-mode/` | `.claude/agents/gwm-*.md` |
| Codex (usuário) | `~/.agents/skills/god-website-mode/` | `~/.codex/agents/gwm-*.toml` |
| Codex (projeto) | `.agents/skills/god-website-mode/` | `.codex/agents/gwm-*.toml` |

Se a sua versão do Codex ainda lê skills de `~/.codex/skills`, rode `CODEX_SKILLS_DIR=~/.codex/skills ./install.sh --codex`.

No Windows sem bash, copie manualmente a pasta `skills/god-website-mode` e os arquivos de `agents/` (Claude Code) ou `codex/agents/` (Codex) para os destinos da tabela. Reinicie o Claude Code ou o Codex depois de instalar.

## Como usar

Claude Code:

```text
/god-website-mode Crie um site original para o Ateliê Moreno, marcenaria sob medida em Curitiba.
Público: arquitetos e clientes finais. Ação principal: pedir orçamento. Páginas: home, projetos,
detalhe de projeto, processo e contato. Use as fotos em ./material.
```

Codex:

```text
$god-website-mode Crie um site original para ... (mesmo briefing)
```

Depois disso, o orquestrador:

1. confere o catálogo (`gwm verify`), cria `.gwm/` no projeto (`gwm init`) e lê o núcleo do catálogo;
2. **Fase 01, Contexto**: registra pedido, escopo, público, ação, restrições e materiais, e classifica as lacunas. Só pergunta ao usuário o que muda intenção, escopo ou compromisso (ORQ-021);
3. **Fase 02, Concepção** (diretor criativo): variáveis do projeto, pelo menos duas hipóteses estruturais, conceito escolhido, ART e NAR. Em paralelo, o construtor prepara o esqueleto técnico;
4. **Fase 03, Sistema**: tipografia, cor e superfícies decididas, e uma amostra renderizada revisada;
5. **Fase 04, Composição**: fichas completas de todas as seções, textos finais, mídia real ou demo completa, componentes e responsividade;
6. **Fase 05, Construção** (construtor): código, rotas, estados, movimento e build;
7. **Fase 06, Verificação** (revisor): VAL, gates G01–G15 e diagnóstico, com issues no formato de divergência executável e ciclo de correção até os gates passarem ou restarem só pendências reais;
8. **Entrega**: `gwm check --final`, varredura do conteúdo público e `.gwm/ENTREGA.md` com o pacote final.

Sem subagentes disponíveis, o orquestrador executa os papéis em sequência, lendo cada arquivo de `papeis/`.

## O contrato `.gwm/`

Criado na raiz de cada projeto. São artefatos de trabalho e não podem ser publicados com o site.

```text
.gwm/
├── projeto.json      contexto, variáveis site.*, hipóteses, conceito, execução, fases, pendências
├── secoes.json       ficha 2.4 de cada seção + mapa de ritmo 2.6
├── decisoes/         CON.json … VAL.json (os 568 IDs, todos triados) + REV.json (complementares ativos)
├── gates.json        G01–G15 com resultado, método e evidência
├── issues.json       relatórios de divergência executável
├── delegacoes/       um delegation_contract por tarefa delegada
├── evidencias/       capturas, logs e relatórios
└── ENTREGA.md        pacote final e dossiê de intenção (ORQ-026)
```

Comandos principais (`python3 <skill>/scripts/gwm.py ...`):

| Comando | Função |
| --- | --- |
| `verify` | integridade e contagem do catálogo |
| `init` | cria ou completa `.gwm/` sem sobrescrever |
| `show nucleo` · `show TIP` · `show TIP-016` · `show REV-029` · `show gates` … | texto exato do catálogo |
| `ids TIP` · `ids REV` | lista compacta para triagem |
| `na CTL-031 --motivo "…"` | marca como não aplicável, com motivo |
| `status <decision_id> implemented\|verified --evidencia … --metodo …` | avança o status com evidência |
| `revisar <decision_id> --motivo "…"` · `impacto <decision_id>` | nova revisão e consumidores a revalidar |
| `delegacao --papel … --fase … --familias …` | gera um `delegation_contract` |
| `check --fase 03` · `check --final` · `fase 03 passed` | condição de avanço e conclusão |
| `gate G07 passed --evidencia … --metodo inspection` | resultado de gate |
| `issue nova` · `issue status` · `issue lista` | divergências |
| `contraste "#5b6470" "#fff"` | razão WCAG sem arredondamento |
| `midia public/` | integridade, formato e dimensões de mídia e fontes |
| `painel` · `scan dist/` | estado geral e varredura do conteúdo público |

## Estrutura do repositório

```text
God-Website-Mod/
├── .claude-plugin/            plugin.json + marketplace.json (Claude Code)
├── assets/icon.png            ícone do plugin e logo do repositório
├── agents/                    subagentes do Claude Code (gerados)
├── codex/agents/              agentes personalizados do Codex (gerados)
├── skills/god-website-mode/   a skill, idêntica para os dois runtimes
│   ├── SKILL.md
│   ├── agents/openai.yaml     metadados de interface do Codex (nome, ícones, cor)
│   ├── assets/                ícones da skill no Codex
│   ├── papeis/                fonte única dos 3 agentes
│   ├── references/            catálogos originais + CHECKSUMS.sha256
│   ├── scripts/               gwm.py, capture.mjs
│   └── templates/ENTREGA.md
├── tools/
│   ├── build_agents.py        regenera agents/ e codex/agents/ a partir de papeis/
│   └── validar.py             validação completa do pacote
├── install.sh
└── LICENSE                    MIT
```

## Manutenção

- Para mudar um agente, edite `skills/god-website-mode/papeis/<papel>.md` e rode `python3 tools/build_agents.py`. Nunca edite `agents/` nem `codex/agents/` diretamente.
- Antes de publicar uma versão, rode `python3 tools/validar.py` e, com o Claude Code instalado, `claude plugin validate .`.
- Os catálogos em `references/` não devem ser editados. Uma nova expansão entra como arquivo novo com o próprio checksum, sem alterar os existentes.

## Status e limites

- Catálogos: versão 1.0, preservados byte a byte.
- Skill, agentes e scripts: versão 1.0. O pacote foi validado com `claude plugin validate`, com parsing dos TOMLs do Codex e com execução real do `gwm.py` e do `capture.mjs` num projeto de teste. A qualidade comparativa de sites produzidos com e sem a skill ainda precisa de testes com briefings reais nos dois runtimes.
- A skill não gera imagens sozinha. Ela usa material do usuário, uma ferramenta de geração de imagem disponível no ambiente, construção controlável (SVG, HTML/CSS, capturas de interfaces construídas) ou acervo licenciado, nessa ordem, e nunca aceita caminho fictício.
- A verificação depende de um navegador (Playwright, MCP de navegador ou equivalente). Sem ele, o revisor registra o que não pôde ser verificado, em vez de aprovar.

## Próximos passos

- Valide exemplos com e sem a skill, usando o mesmo briefing e o mesmo modelo. Publique capturas e métricas, incluindo falhas.
- Preserve os direitos de terceiros: use referências como insumo analítico e crie designs e ativos originais.
- Mantenha credenciais e projetos privados fora do repositório.

## Licença

MIT © Osenhorjosé. Veja [LICENSE](LICENSE).
