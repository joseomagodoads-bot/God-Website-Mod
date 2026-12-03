<p align="center">
  <img src="assets/icon.png" alt="God Website Mod" width="200">
</p>

<h1 align="center">God Website Mod</h1>

<p align="center"><strong>A free, open source website design skill for Claude Code and Codex.</strong></p>
<p align="center">Created by <a href="https://github.com/joseomagodoads-bot">José Kawan</a>.</p>
<p align="center"><a href="README.md">Português</a> · English</p>

**God Website Mod**, also called **God Website Mode**, helps AI coding agents create, rebuild and audit websites and landing pages. It guides content, visual design, implementation and browser verification through a shared decision record. The installation identifier remains `god-website-mode`.

The skill includes **643 catalog parameters**, **five available specialist roles** and a **six-phase workflow**. It is free under the [MIT license](LICENSE). Claude Code, Codex, model usage, hosting and other external services may have their own costs.

## What is included

- **568 master parameters** across 17 families, covering context, content, typography, color, composition, components, responsiveness, motion, implementation and review.
- **75 complementary parameters**: 35 mechanisms and 40 specializations, used when relevant to the project. New projects use a lean profile with family triage and selected individual decisions; the complete profile retains all 568 individual records. Complementary mechanisms are selected as needed.
- **One orchestrator and an adaptive specialist team**, with definitions generated for Claude Code and Codex from the same source.
- **`gwm.py`**, a Python standard-library tool for catalog lookup, decision records, phase checks, review issues, contrast calculations and media checks.
- **`capture.mjs`**, an optional Playwright tool for screenshots and browser checks, including overflow, broken assets, empty links and visible placeholder text.
- **Original catalog files with SHA-256 checksums**, checked during installation and project setup.

Use it for a new business website, a landing page, a portfolio, a redesign or an interface audit. It is intended for a complete project workflow; a small CSS change generally does not need the full process.

## Install

The commands below install the package from the official repository's default branch, `main`.

### Lean workflow (1.1)

`gwm init` defaults to `--perfil enxuto` for new projects. Use `gwm triagem TIP --ids TIP-006,TIP-009 --motivo "Loading and fallback need verification; other choices are in tokens"` to activate decisions. Family triage does not claim all parameters are verified. `--perfil completo` keeps the full audit; existing projects without a profile retain their original behavior.

Six phases, two structural concepts, the rendered sample, generic-design diagnosis and all 15 quality gates remain. Simple sites use the orchestrator, builder and reviewer; optional `gwm-conteudo-midia` and `gwm-sistema-visual` split independent content/assets and visual-system work. Do not activate all roles by default.

The capture script defaults to four full-page screenshots at 320, 390, 768 and 1440 pixels; section and fold captures are opt-in. It checks actual rendered `hidden` violations and invisible keyboard focus; application-specific purchase and panel lifecycle tests remain required. Portuguese prose such as “todo mês” no longer matches TODO markers.

`node <skill>/scripts/brand.mjs` queries the author-supplied 100-font and 100-color registries with optional presets and freshly calculated contrast. These are suggestions, not verified licenses or mandatory palettes. Read [usage and provenance](skills/god-website-mode/references/brand/uso.md).

Version 1.1.1 adds an [optional comparison protocol](skills/god-website-mode/references/comparacao-controlada.md): isolated contexts, preserved first runnable versions before external review, separate stage timings and correction provenance. Review guidance covers invisible focus targets, disabled quantity controls, immediate reopening after checkout, missing icon glyphs and mobile text spacing. Final checks highlight unapproved gates even when the contract is valid.

No fixed speedup is claimed. Compare initial and final versions with the same task, model, resources, time budget and test coverage. A shared reviewer can improve both outputs; do not attribute that improvement entirely to the skill. The baseline retains the model's normal capabilities and self-review. Comparison records are not required for ordinary website projects.

## Requirements

| Requirement | Purpose |
| --- | --- |
| Claude Code or Codex | Runs the skill and its agents |
| Python 3.8+ | Runs `gwm.py` and the package scripts |
| Python 3.11+ | Recommended for full package validation, including Codex TOML parsing with `tomllib` |
| Git and Bash | Clone the repository and use `install.sh` |
| Node.js and Playwright | Optional automated browser captures; Node.js 24 is recommended |

For Playwright, check the current [supported operating systems and Node.js versions](https://playwright.dev/docs/intro#system-requirements). A browser or browser MCP already available in your agent environment can also provide review evidence. Network and tool permissions depend on that environment.

### Claude Code plugin

Run these commands inside Claude Code:

```text
/plugin marketplace add joseomagodoads-bot/God-Website-Mod#main
/plugin install god-website-mode@god-website-mode
```

The plugin skill is `/god-website-mode:god-website-mode`. The specialist agents are available with the `god-website-mode:` prefix.

### Claude Code and Codex installer

```bash
git clone --branch main --single-branch https://github.com/joseomagodoads-bot/God-Website-Mod.git
cd God-Website-Mod
./install.sh
```

The default installs the skill and all five role definitions for both runtimes in your user account. To select another scope, use one of these options instead:

| Command | Result |
| --- | --- |
| `./install.sh --claude` | Claude Code only |
| `./install.sh --codex` | Codex only |
| `./install.sh --projeto /path/to/your-site` | Install inside a project |
| `./install.sh --link` | Use symbolic links for local development |
| `./install.sh --desinstalar` | Remove the user-scope installation |

For removal in another scope, add the same runtime and project options used at installation. Reinstalling replaces the files at the selected destinations; keep your own changes in the source checkout.

| Runtime | User skill directory | User agent directory |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/god-website-mode/` | `~/.claude/agents/` |
| Codex | `~/.agents/skills/god-website-mode/` | `~/.codex/agents/` by default, or the configured `CODEX_HOME` agent directory |

Project installation uses `.claude/skills/` and `.claude/agents/` for Claude Code, or `.agents/skills/` and `.codex/agents/` for Codex. On Windows without Bash, copy `skills/god-website-mode/` and the corresponding files from `agents/` or `codex/agents/` to those destinations. Start a new runtime session if the installed skill is not yet available.

For automated captures, install Playwright in the website project where the capture script will run:

```bash
npm i -D playwright
npx playwright install chromium
```

## Start a project

The prompts below are **usage examples**, not completed projects or performance results. Replace the fictional business and asset paths with your own details.

**Claude Code plugin example:**

```text
/god-website-mode:god-website-mode Create an original website for a custom furniture studio.
Audience: architects and homeowners. Main action: request a quote.
Pages: home, projects, project detail, process and contact.
Use my approved photos in ./material. Write the site in English.
```

For installation through `install.sh`, invoke `/god-website-mode` instead.

**Codex example:**

```text
$god-website-mode Rebuild my existing portfolio using the materials in ./material.
Keep the current project URLs and contact flow. Define the typography, colors,
page structure and responsive behavior, then verify the result in the browser.
```

For an audit, ask the skill to review an existing site and report findings without implementing changes. Provide the URL or project path and the scope to inspect.

## Agents and workflow

| Agent | Responsibility |
| --- | --- |
| `gwm-diretor-criativo` | Strategy, narrative, copy, art direction, typography, color and media |
| `gwm-construtor` | Components, responsive behavior, interaction, motion and implementation |
| `gwm-revisor` | Browser review, quality gates and actionable findings |

The orchestrator coordinates the team and maintains the shared decisions. Without specialist subagents, it reads the role definitions and performs the roles sequentially.

| Phase | Expected work |
| --- | --- |
| 01. Context | Scope, audience, primary action, constraints and available materials |
| 02. Concept | Distinct structural options and a documented direction |
| 03. System | Typography, color, surfaces and a rendered sample |
| 04. Composition | Complete page content, media, components and responsive decisions |
| 05. Construction | Implementation, routes, states, interactions and a runnable build |
| 06. Verification | Browser evidence, quality gates, findings and corrective review |

The workflow requires phase checks and evidence before completion. It also records unresolved limitations instead of treating an unverified result as approved.

## Project records and commands

Each website project gets a `.gwm/` directory containing `projeto.json`, `secoes.json`, parameter decisions, `gates.json`, `issues.json`, delegation records and review evidence. The final handoff is `.gwm/ENTREGA.md`. Keep these working records outside the published website output.

From this repository, inspect the catalog and CLI with:

```bash
python3 skills/god-website-mode/scripts/gwm.py verify
python3 skills/god-website-mode/scripts/gwm.py show nucleo
python3 skills/god-website-mode/scripts/gwm.py --help
```

For a website project, pass `--raiz /path/to/your-site` before the subcommand. `init` creates its records; `painel` shows their status; `check --fase 03` checks a phase; `check --final` checks the final handoff. The skill coordinates these commands during execution. Use the absolute path to the installed `gwm.py` when working outside this checkout.

## Limits and verification

- Browser verification requires an available browser. Without one, review coverage must be recorded as incomplete.
- Image generation depends on tools available in your environment. The skill can use provided assets, licensed media or suitable generated assets; it does not include an image model.
- Catalog checks and automated validation verify specific properties. They do not establish conversion performance, search rankings or superiority over another workflow.
- Comparative results from real briefs across both runtimes remain to be established. The usage examples above are not benchmarks.
- A live website still needs the hosting, credentials and external integrations required by its own scope.

## Contribute and get help

Read [CONTRIBUTING.md](CONTRIBUTING.md) before proposing changes. Use [GitHub Issues](https://github.com/joseomagodoads-bot/God-Website-Mod/issues) for reproducible problems and feature requests. Include your runtime, relevant command, expected result, actual result and sanitized logs or screenshots.

Agent definitions are maintained in `skills/god-website-mode/papeis/`. After changing a role, run `python3 tools/build_agents.py` to regenerate its runtime files. Preserve catalog files in `references/` and their recorded checksums.

Before submitting a change, run `python3 tools/validar.py`. Use Python 3.11+ for its TOML checks; run `claude plugin validate .` when the Claude Code CLI is available. A successful package check does not replace testing a real website in the intended runtime.

## Author and license

**Created and maintained by [José Kawan](https://github.com/joseomagodoads-bot).**

God Website Mod is distributed under the [MIT license](LICENSE), including permission for commercial use under its terms. Claude Code and Codex are compatible tools used to run the skill.
