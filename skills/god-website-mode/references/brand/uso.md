# Fontes e cores sob demanda

Consultar quando a identidade ainda não define uma fonte ou cor. Preservar a marca, as restrições e os materiais do cliente. Não ler os 200 registros para cada projeto; buscar até cinco candidatos e escolher pelo conteúdo e pela composição. As opções não são regras estéticas nem substituem o conceito.

De `<SKILL_DIR>`, executar:

```bash
node scripts/brand.mjs fonts --search editorial --role marca --limit 3
node scripts/brand.mjs fonts --name "Fraunces"
node scripts/brand.mjs colors --category neutro_superficie --limit 5
node scripts/brand.mjs colors --sector luxo_beleza
node scripts/brand.mjs presets fonts
node scripts/brand.mjs presets fonts luxo_editorial
node scripts/brand.mjs presets colors luxo_editorial
node scripts/brand.mjs contrast "#FFFFFF" "#6366F1"
node scripts/brand.mjs validate
```

Fora dessa pasta, usar o caminho absoluto de `scripts/brand.mjs`. Requer Node.js 18+; não usa pacote externo, rede ou `package.json`. O limite padrão é cinco; `--limit 100` é uma consulta explícita ao conjunto completo. Nome/preset desconhecido não escolhe outro silenciosamente. `contrast` retorna código 1 quando o par falha em 4,5:1 para texto normal, 2 para entrada inválida e 0 quando passa; a decisão usa a razão sem arredondar. `validate` verifica estrutura local, devolve avisos para recomendações inadequadas e retorna 1 somente para erros de estrutura.

## Aplicar ao projeto

- Selecionar apenas famílias e pesos usados. Os papéis marca/subtítulo/texto podem compartilhar a mesma família; não carregar três só porque o preset lista três. `DEFAULT_FONTS_BY_ROLE` é dado legado e não é aplicado pela consulta.
- Conferir a licença e o arquivo/serviço da fonte escolhida. Os URLs são caminhos de consulta, não prova de disponibilidade. Definir `font-display`, fallback e testar acentos, números, quebras e fonte bloqueada no navegador.
- Calcular os pares realmente usados. O contraste armazenado no catálogo é uma sugestão recebida; a ferramenta sempre recalcula. `presets colors` mostra texto/fundo, texto/superfície e cores de destaque caso sejam usadas como texto, além de sugerir preto ou branco sobre cada destaque. Verificar também estados e tema escuro.
- Não tratar uma razão como certificação do site. Cores translúcidas, sobreposições, fotos e gradientes exigem avaliar a composição real. A regra de 3:1 tem usos específicos; `largeTextAA` só se aplica quando o tamanho/peso é elegível. Uma borda decorativa não tem a mesma função que um indicador indispensável de controle.
- Não copiar o catálogo ou esta consulta para o bundle público. Incluir somente os tokens e ativos efetivamente usados.

## Proveniência e limites

Dados recebidos de José Kawan nos arquivos `brand_fonts_100.js` e `brand_colors_100.js`. Os exports de dados foram preservados em módulos `.mjs` (100 fontes, 100 cores, oito combinações tipográficas e oito paletas). Os helpers originais que escolhiam defaults silenciosos e arredondavam contraste não foram incorporados. Os cabeçalhos foram corrigidos para não afirmar verificação online que não ocorreu.

As atribuições de cores a marcas e as URLs foram fornecidas no arquivo original, não conferidas online. O arquivo de fontes não informa licenças nem inclui os arquivos de fonte. Verificar esses pontos somente para os candidatos escolhidos, usando fontes oficiais quando necessário.

Na revisão numérica inicial, quatro pares recomendados do catálogo não alcançaram 4,5:1: Adobe Red com `#0F172A`, Coca-Cola Red com branco, Alipay Trust Blue com `#0F172A` e Tailwind Indigo 500 com branco. A consulta sinaliza esses casos e preserva o dado original para rastreabilidade.

Executar a partir da raiz do repositório para testar a ferramenta:

```bash
node tools/teste_brand.mjs
```
