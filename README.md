<p align="center">
  <img src="assets/icon.png" alt="God Website Mod — skill de criação de websites" width="200">
</p>

<h1 align="center">God Website Mod</h1>

<p align="center"><strong>Skill gratuita e open source para criar e auditar websites e landing pages com Claude Code e Codex.</strong></p>

<p align="center">Criado e desenvolvido por <a href="https://github.com/joseomagodoads-bot"><strong>José Kawan</strong></a> · <a href="LICENSE">Licença MIT</a> · <a href="README.en.md">English documentation</a></p>

O **God Website Mod**, também identificado como **God Website Mode** (`god-website-mode`), transforma um briefing em decisões de conteúdo, web design, implementação frontend e validação. Um orquestrador conduz **seis fases**, com **equipe proporcional ao projeto** e um catálogo consultável de **643 parâmetros**. As decisões ficam registradas em um contrato versionado, e a revisão exige evidência do site renderizado.

Use a skill para construir uma landing page, um site institucional ou um portfólio, reconstruir um site existente ou auditar sua interface. O processo cobre narrativa, textos, tipografia, cores, componentes, responsividade e verificação no navegador. O pacote é gratuito; o uso do Claude Code, do Codex e de serviços externos segue as condições de cada serviço.

**Comece por:** [instalação](#instalação) · [exemplos de uso](#exemplos-de-briefing) · [perguntas frequentes](#perguntas-frequentes) · [contribuições](CONTRIBUTING.md).

## Para quem é

- Desenvolvedores e designers que usam agentes de IA para construir interfaces web.
- Profissionais e equipes que precisam traduzir um briefing em um site com conteúdo, componentes e comportamento definidos.
- Quem quer revisar um site com decisões rastreáveis e evidências por página e viewport.

A skill orienta o trabalho dentro do seu ambiente de desenvolvimento. Para um ajuste pontual de CSS ou uma dúvida rápida de frontend, o fluxo completo costuma ser desnecessário.

## O que está incluído

- **Catálogos originais, intactos:** 568 parâmetros mestres em 17 famílias e 75 definições complementares (35 mecanismos e 40 especializações), 643 no total. O SHA-256 de cada arquivo está em [`CHECKSUMS.sha256`](skills/god-website-mode/references/CHECKSUMS.sha256) e é conferido na instalação e no início de cada projeto.
- **Skill orquestradora** (`SKILL.md`): as fases 01 a 06 da "Ordem de resolução", com a condição de avanço de cada uma.
- **Cinco papéis disponíveis** gerados a partir de uma fonte única (`papeis/`), cada um acumulando papéis da tabela de roteamento do catálogo:

| Agente | Papéis do catálogo | Famílias |
| --- | --- | --- |
| `gwm-diretor-criativo` | Estrategista de conteúdo e narrativa · Diretor de arte / compositor · Especialista em tipografia · Especialista em cor e acabamento · Produtor de mídia e dados demonstrativos | CON (concepção), NAR, CPY, ART, COM, TIP, COR, SUP, MID, DEM |
| `gwm-construtor` | Arquiteto de componentes · Especialista em interação · Integrador / construtor | CTL, CMP, RSP, MOT, ENG |
| `gwm-revisor` | Revisor de qualidade | VAL, gates G01–G15, diagnóstico de resultado genérico |
| `gwm-conteudo-midia` (opcional) | Conteúdo, mídia e demonstrações | CPY, MID, DEM e NAR quando delegado |
| `gwm-sistema-visual` (opcional) | Tipografia, cor e acabamento | TIP, COR, SUP |

  O orquestrador (a própria skill, na sessão principal) é o **Orquestrador / diretor do projeto**: CON de contexto, ORQ e gates finais.
- **`scripts/gwm.py`** (Python, só biblioteca padrão): consulta o catálogo pelo texto exato, cria e valida o contrato `.gwm/` e bloqueia cada fase até sua condição ser cumprida.
- **`scripts/capture.mjs`** (Node + Playwright, opcional): uma captura completa por rota/viewport por padrão, com seções e primeira dobra opcionais; relatório de assets, overflow, fontes, elementos `hidden` ainda visíveis e foco oculto durante Tab. Não substitui testes dos fluxos.
- **`scripts/brand.mjs`**: consulta local de 100 fontes e 100 cores fornecidas pelo autor, 16 presets opcionais e contraste recalculado. As atribuições e a disponibilidade online não são garantidas; conferir a fonte escolhida e sua licença.

## Menos registro, mesma revisão

Projetos novos usam `gwm init --perfil enxuto` por padrão. Não são criadas 568 decisões vazias. Registrar uma triagem por família e ativar somente IDs com risco, dependências ou exceções, por exemplo:

```bash
python3 <skill>/scripts/gwm.py triagem TIP --ids TIP-006,TIP-009 --motivo "Testar carregamento e fallback; escolhas restantes nos tokens"
```

`gwm init --perfil completo` mantém a auditoria individual. Projetos antigos sem perfil continuam completos; rodar `init` novamente preserva o estado. As seis fases, duas direções conceituais, amostra renderizada, diagnóstico de composição e G01–G15 permanecem. Nenhum registro omitido vira “verificado”.

Para site simples, o orquestrador pode assumir a direção e trabalhar com construtor e revisor. Os dois especialistas adicionais são opcionais, acionados quando conteúdo/mídia ou sistema visual têm trabalho independente. Mais agentes não são uma meta. Os catálogos de fontes e cores ajudam a escolher, sem impor um preset.

A versão 1.1 corrige o falso positivo de “todo mês”, reduz capturas duplicadas por padrão e proíbe aprovação de famílias inteiras com uma única chamada `status ... verified`. Consulte a [matriz prática de revisão](skills/god-website-mode/references/verificacao-pratica.md) e o [guia de fontes e cores](skills/god-website-mode/references/brand/uso.md).

A atualização 1.1.1 acrescenta um [protocolo opcional para comparar com/sem skill](skills/god-website-mode/references/comparacao-controlada.md): contextos independentes, primeira versão preservada antes de revisão externa, tempos por etapa e identificação de quem pediu cada correção. A matriz de revisão inclui regressões de foco, avisos invisíveis, reabertura após checkout, símbolos e espaçamento mobile. O relatório final destaca gates não aprovados mesmo quando o contrato está íntegro.

Ainda é necessário repetir o benchmark para medir o ganho de tempo. Compare resultados iniciais e finais com o mesmo briefing/modelo, recursos, orçamento de tempo e bateria de testes; não atribua diferença de qualidade exclusivamente à skill quando uma versão recebeu mais revisão. Sem skill não significa sem capacidades normais do modelo nem sem revisão própria. O protocolo de comparação não acrescenta registros obrigatórios a sites comuns.

## Instalação

Os comandos abaixo instalam o pacote da branch principal `main` do repositório oficial.

Requisitos: `python3` (3.8+) para o script da skill e Bash para `install.sh`. Para contribuir e executar a validação completa, incluindo os TOMLs, use Python 3.11+.

Para capturas automáticas, recomendamos Node.js 24 e uma versão compatível do Playwright; consulte os [requisitos oficiais](https://playwright.dev/docs/intro#system-requirements). No projeto do site:

```bash
npm i -D playwright
npx playwright install chromium
```

Você também pode usar o navegador/MCP já disponível no seu ambiente. Instalar dependências, baixar fontes e abrir páginas depende das permissões de rede e execução do runtime utilizado.

### Claude Code: como plugin (recomendado)

```text
/plugin marketplace add https://github.com/joseomagodoads-bot/God-Website-Mod.git#main
/plugin install god-website-mode@god-website-mode
```

A skill aparece como `/god-website-mode:god-website-mode` e os agentes como `god-website-mode:gwm-diretor-criativo`, `god-website-mode:gwm-construtor` e `god-website-mode:gwm-revisor`.

### Claude Code e Codex: pelo instalador

```bash
git clone --branch main --single-branch https://github.com/joseomagodoads-bot/God-Website-Mod.git
cd God-Website-Mod
./install.sh
```

O comando padrão instala a skill e os cinco papéis disponíveis para Claude Code e Codex no seu usuário. Para escolher outro escopo, use uma das opções abaixo no lugar de `./install.sh`:

| Comando | Resultado |
| --- | --- |
| `./install.sh --codex` | Somente Codex |
| `./install.sh --claude` | Somente Claude Code |
| `./install.sh --projeto ~/meu-site` | Instalação dentro de um projeto |
| `./install.sh --link` | Links simbólicos para desenvolvimento local |
| `./install.sh --desinstalar` | Remove a instalação do usuário |

Para remover uma instalação de outro escopo, acrescente as mesmas opções de runtime e projeto usadas ao instalar. Reinstalar substitui os arquivos nos destinos selecionados; mantenha suas alterações na cópia de desenvolvimento.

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

Se você instalou como plugin, use `/god-website-mode:god-website-mode`. O exemplo abaixo usa a instalação direta da skill.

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

### Exemplos de briefing

Estes são exemplos de pedidos para adaptar ao seu projeto, não demonstrações de resultados já produzidos. No Claude Code ou no Codex, acrescente o comando da skill antes do briefing.

**Landing page de serviço**

```text
Crie uma landing page para meu serviço de fotografia de produtos. Público: pequenas lojas
virtuais. Ação principal: solicitar orçamento. Use meus trabalhos em ./material e os dados
confirmados em ./briefing.md. Inclua serviços, portfólio, processo, dúvidas e contato.
Verifique a página em celular e desktop.
```

**Site institucional ou portfólio**

```text
Crie um site para meu estúdio de arquitetura com início, projetos, sobre e contato.
Use as fotos e informações fornecidas em ./material. Defina a direção visual a partir
do público e dos projetos. Implemente navegação, estados e layouts responsivos.
```

**Auditoria de site existente**

```text
Audite o site deste repositório nas rotas /, /servicos e /contato. Verifique hierarquia,
textos, responsividade, acessibilidade e interações. Registre os problemas com evidências
e proponha correções priorizadas antes de alterar a implementação.
```

## O contrato `.gwm/`

Criado na raiz de cada projeto. São artefatos de trabalho e não podem ser publicados com o site.

```text
.gwm/
├── projeto.json      contexto, variáveis site.*, hipóteses, conceito, execução, fases, pendências
├── secoes.json       ficha 2.4 de cada seção + mapa de ritmo 2.6
├── decisoes/         triagem por família e IDs ativos; 568 registros apenas no perfil completo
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
| `init [--perfil enxuto\|completo]` | cria ou completa `.gwm/` sem sobrescrever |
| `triagem FAM --ids ID,ID --motivo "…"` | seleciona decisões ativas no perfil enxuto |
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
├── .claude/settings.json      configuração de autoria automática ao trabalhar neste repo
├── .claude-plugin/            plugin.json + marketplace.json (Claude Code)
├── assets/icon.png            ícone do plugin e logo do repositório
├── agents/                    subagentes do Claude Code (gerados)
├── codex/agents/              agentes personalizados do Codex (gerados)
├── skills/god-website-mode/   a skill, idêntica para os dois runtimes
│   ├── SKILL.md
│   ├── agents/openai.yaml     metadados de interface do Codex (nome, ícones, cor)
│   ├── assets/                ícones da skill no Codex
│   ├── papeis/                fonte única dos cinco papéis
│   ├── references/            catálogos originais, fontes/cores e revisão prática
│   ├── scripts/               gwm.py, capture.mjs, brand.mjs
│   └── templates/ENTREGA.md
├── tools/
│   ├── build_agents.py        regenera agents/ e codex/agents/ a partir de papeis/
│   └── validar.py             validação completa do pacote
├── install.sh
├── README.en.md               documentação em inglês
├── CONTRIBUTING.md            como reportar problemas e contribuir
├── CITATION.cff               autoria e referência do projeto
└── LICENSE                    MIT
```

## Manutenção

- Para mudar um agente, edite `skills/god-website-mode/papeis/<papel>.md` e rode `python3 tools/build_agents.py`. Nunca edite `agents/` nem `codex/agents/` diretamente.
- Antes de publicar uma versão, rode `python3 tools/validar.py`, `node tools/teste_capture.mjs` com navegador disponível e, com o Claude Code instalado, `claude plugin validate .`.
- Os catálogos em `references/` não devem ser editados. Uma nova expansão entra como arquivo novo com o próprio checksum, sem alterar os existentes.

Veja [CONTRIBUTING.md](CONTRIBUTING.md) para enviar correções, relatar problemas de instalação e documentar exemplos reproduzíveis.

## Status e limites

- Catálogos: versão 1.0, preservados byte a byte.
- Skill, agentes e scripts: versão 1.1.1. A validação automatizada cobre integridade dos catálogos, sincronização de agentes, metadados, comandos, ícones e o contrato das seis fases. `claude plugin validate .` depende da CLI do Claude Code instalada. A validação do pacote não comprova a qualidade comparativa de sites produzidos com e sem a skill; isso ainda precisa de testes com briefings reais nos dois runtimes.
- A skill não gera imagens sozinha. Ela usa material do usuário, uma ferramenta de geração de imagem disponível no ambiente, construção controlável (SVG, HTML/CSS, capturas de interfaces construídas) ou acervo licenciado, nessa ordem, e nunca aceita caminho fictício.
- A verificação depende de um navegador (Playwright, MCP de navegador ou equivalente). Sem ele, o revisor registra o que não pôde ser verificado, em vez de aprovar.

## Perguntas frequentes

### É gratuito? Posso usar em projetos comerciais?

O código e os catálogos deste repositório são distribuídos sob a [licença MIT](LICENSE). O pacote não cobra pelo uso. Custos de modelos, assinaturas, APIs, hospedagem e ferramentas externas dependem dos serviços escolhidos.

### Funciona com Claude Code e Codex?

O repositório inclui a mesma skill para os dois runtimes e adaptações dos cinco papéis para cada um. A disponibilidade de subagentes, navegador, rede e geração de imagens depende do ambiente. Sem subagentes, a skill orienta a execução dos papéis em sequência.

### É um construtor de sites independente?

É uma skill instalada no seu ambiente de agentes. Ela orienta a criação ou auditoria dos arquivos de um projeto. Hospedagem, domínio e publicação são etapas do projeto e precisam ser configurados conforme o ambiente escolhido.

### O que significa “643 parâmetros”?

São 568 parâmetros mestres e 75 definições complementares do catálogo. No perfil enxuto, cada família recebe triagem curta e somente decisões que precisam de acompanhamento ganham registro individual. No perfil completo, os 568 parâmetros recebem decisão ou justificativa de não aplicação. As definições complementares são usadas quando o escopo exige.

### Onde encontro ajuda ou envio um exemplo?

Abra uma [issue](https://github.com/joseomagodoads-bot/God-Website-Mod/issues) com o runtime, a versão, o comando usado e o resultado observado. Para compartilhar um exemplo, inclua briefing, capturas e limitações verificadas. Veja o [guia de contribuição](CONTRIBUTING.md).

## Como contribuir

- Valide exemplos com e sem a skill, usando o mesmo briefing e o mesmo modelo. Publique capturas e métricas, incluindo falhas.
- Preserve os direitos de terceiros: use referências como insumo analítico e crie designs e ativos originais.
- Mantenha credenciais e projetos privados fora do repositório.

## Autoria e licença

**Criado e desenvolvido por [José Kawan](https://github.com/joseomagodoads-bot).**

MIT © 2026 José Kawan. Veja [LICENSE](LICENSE). Para referenciar o projeto, use os dados de autoria em [CITATION.cff](CITATION.cff).
