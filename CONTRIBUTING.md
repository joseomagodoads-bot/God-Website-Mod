# Contribuindo com o God Website Mod

O God Website Mod foi criado por [José Kawan](https://github.com/joseomagodoads-bot). São bem-vindas correções de instalação, documentação, acessibilidade, scripts e exemplos reproduzíveis.

## Reportar um problema

Abra uma [issue](https://github.com/joseomagodoads-bot/God-Website-Mod/issues) em português ou inglês e informe:

- Sistema operacional, runtime usado (Claude Code ou Codex) e versões relevantes.
- Forma de instalação, branch ou commit e comando executado.
- O resultado esperado, o que aconteceu e os passos para reproduzir.
- Logs ou capturas úteis, com dados privados removidos.

Para problemas em um site produzido com a skill, inclua o briefing e as condições de reprodução. Um relato deve distinguir o problema do pacote, a limitação do ambiente e a qualidade do resultado gerado quando houver evidências para isso.

## Preparar uma alteração

Use a branch `main` atualizada como base. Abra uma branch para sua alteração e descreva no pull request o problema, a mudança e a verificação feita.

Use Python 3.11+ para executar todas as verificações, incluindo o parsing de TOML:

```bash
python3 tools/validar.py
```

Com a CLI do Claude Code disponível, valide também o plugin:

```bash
claude plugin validate .
```

O validador executa o teste do contrato das seis fases. A validação dos scripts não substitui a verificação de uma página renderizada. Informe quais verificações você executou e quais dependiam de ferramentas indisponíveis.

## Agentes e catálogo

- Edite os papéis em `skills/god-website-mode/papeis/` e execute `python3 tools/build_agents.py`. Os arquivos em `agents/` e `codex/agents/` são gerados.
- Preserve os catálogos originais e seus checksums em `skills/god-website-mode/references/`. Proponha expansões em arquivos novos, com documentação e checksum próprios.
- Preserve os identificadores de instalação, as informações de autoria e a licença do projeto.

## Compartilhar exemplos

Para que outras pessoas possam avaliar um resultado, inclua briefing, runtime, modelo e versão usados, commit da skill, capturas em celular e desktop e limitações observadas. Publique somente conteúdo e ativos que você possa compartilhar.

Identifique dados demonstrativos e registre falhas. Só apresente comparações de qualidade ou desempenho quando o método e as evidências estiverem disponíveis.

## Autoria

O projeto é de José Kawan. Contribuições devem identificar seus autores de forma correta. Ferramentas de IA usadas no trabalho podem ser mencionadas quando isso ajudar a reproduzir o processo; os créditos do projeto devem permanecer atribuídos ao seu criador.

O arquivo [`.claude/settings.json`](.claude/settings.json) desativa os rodapés automáticos de atribuição do Claude Code ao trabalhar neste repositório. Essa configuração não altera commits já publicados. Referência: [configurações de atribuição do Claude Code](https://code.claude.com/docs/en/settings-reference).
