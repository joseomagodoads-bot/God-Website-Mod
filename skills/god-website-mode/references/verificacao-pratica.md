# Verificação do resultado

Aplicar aos estados e rotas do escopo. Registrar navegador, versão do site, viewport, ação, resultado observado e arquivo de evidência, quando existente. Uma captura vista apenas na sessão pode sustentar a observação descrita, mas não é um arquivo salvo: declarar essa limitação e não inventar caminho. Reutilizar um relatório com casos identificados em vez de criar um arquivo por parâmetro. Esta matriz complementa G01–G15; não constitui certificação WCAG.

| Área | Verificar | Evidência útil |
| --- | --- | --- |
| Fluxo principal | Percorrer a tarefa da entrada ao resultado, incluindo validação, erro e repetição | Teste com passos, valores esperados e observados |
| Loja | Filtrar, adicionar, alterar quantidade, remover, aplicar frete/assinatura, concluir; conferir total e estado após concluir | Asserções de totais com valores calculados independentemente do código da loja |
| Camadas | Abrir e conferir foco dentro; Tab/Shift+Tab; Esc; foco retorna ao acionador; camada fechada não recebe Tab | Teste após a transição, com `document.activeElement` e visibilidade efetiva |
| Ocultação | Verificar se o elemento realmente desapareceu e se seus controles deixaram a navegação | `toBeHidden()`/estilo calculado e teste de teclado; apenas `hidden=true` não basta |
| Responsividade | 320, 390, 768 e 1440 px; título, logo, preços, controles, cortes e rolagem lateral | Capturas vistas pelo revisor e medição de overflow |
| Breakpoints | Testar imediatamente antes/depois de uma regra que reorganiza conteúdo | Captura adicional somente da faixa que apresentou dúvida |
| Cabeçalho fixo | Clicar âncoras e conferir título/controle abaixo do topo | Posição renderizada após a navegação |
| Fontes | Confirmar arquivo carregado; bloquear sua requisição em novo contexto e verificar fallback, inclusive símbolos Unicode | Relatório de rede e captura do cenário sem fonte; se um ícone vira quadrado, substituir por SVG e reexaminar |
| Cor | Calcular contraste dos pares aplicados e conferir produtos/ilustrações sobre as superfícies | Razão numérica e inspeção da composição; uma não substitui a outra |
| Tema | Testar claro/escuro quando suportado ou imposto pelo visualizador | Capturas de cada cenário aplicável; não inventar um tema extra |
| Movimento | Emular movimento reduzido e verificar animações/transições e comportamento | Cenário reduzido executado, além da presença da regra CSS |
| Recursos | Falhas de rede, console, imagens, ícone da aba, fontes e links | Log desde antes da navegação, incluindo 404 e `pageerror` |
| Peso | Somar recursos do mesmo cenário, incluindo fontes externas e cache controlado | Bytes e requisições com condição de medição explícita |
| Conteúdo público | Copy pronta, metadados, ausência de IDs, nomes de agentes e `.gwm/` | `gwm scan` na saída publicada e inspeção de módulos/assets servidos |

## Capturas com uma pergunta

Executar `node "<SKILL_DIR>/scripts/capture.mjs" --help` para opções. Por padrão, produzir uma imagem de página inteira por rota e viewport. Pedir `--secoes` ou `--dobra` apenas para regiões que precisam de detalhe. `--tema dark`, fonte bloqueada e movimento reduzido são cenários distintos; nomear a pasta da rodada para não misturar evidências.

O relatório automático de captura é uma triagem. A amostragem de Tab aponta suspeitas: conferir controles nativos visualmente ocultos com rótulo estilizado e estados que revelam o foco por transição antes de registrar um defeito. Ele não escolhe produtos, não confere regras comerciais e não comprova restauração de foco após abrir e fechar cada painel. O projeto precisa de testes próprios para essas ações. Os helpers exportados por `capture.mjs` podem apoiar as asserções, mas não substituem os passos do fluxo.

## Casos que não podem passar só pelo atributo

- Rodapé da sacola: após concluir, total antigo e botões anteriores não devem aparecer nem receber foco. CSS `display:flex` pode anular a ocultação esperada. Uma regra `[hidden] { display: none !important; }` pode ser apropriada, respeitando componentes e `hidden="until-found"`; conferir o comportamento efetivo. Iniciar imediatamente uma nova sacola e verificar o resultado também após transições, rolagem e timers pendentes; callbacks do pedido anterior não podem fechar ou sobrescrever o novo estado.
- Painel com transição: chamar `focus()` enquanto `visibility:hidden` ainda está ativo pode não mover o foco. Abrir, esperar o estado visível de forma determinística e confirmar foco. Evitar um tempo fixo arbitrário como prova.
- Foco de retorno e de atualização: guardar o acionador e restaurar foco quando ainda existe e pode recebê-lo; definir destino alternativo quando foi removido ou desabilitado. Testar quantidade no limite mínimo/máximo e remoção do item pelo teclado: se o botão focado fica `disabled` ou desaparece, o foco deve ir para um controle pertinente e utilizável.
- Camadas fechadas e toasts expirados: `opacity:0` ainda permite foco; `aria-hidden` sozinho não retira controles da ordem de Tab. Usar `hidden`, `inert`, desmontagem ou mecanismo equivalente conforme o estado, e verificar ocultação efetiva e teclado após a transição.
- Quebras de texto: ocultar um `<br>` no mobile pode unir palavras. Preservar um espaço no texto e conferir a frase renderizada dos dois lados do breakpoint.
- Compra: não executar pagamento real como teste sem autorização. Em demonstração, comunicar que o resultado é simulado. Verificar separadamente a integração real quando ela fizer parte do escopo e houver ambiente de teste.

## Limites e rechecagem

Não chamar “verificados” itens apenas relacionados a uma captura. Apontar o caso executado e a região/estado observados. Gate aprovado requer evidência real; “registrado” e `gwm check --final` sem erros comprovam consistência dos registros, não execução nem aprovação dos testes. Se G12 não foi executado, declarar a lacuna: ela não prova um defeito de movimento nem permite aprovar o gate.

Depois de uma correção, repetir o caso que falhou e suas dependências. Alteração no cálculo exige reexecutar totais; alteração em CSS global exige conferir as larguras afetadas; mudança local de legenda não exige repetir toda a bateria de rede. Guardar capturas anteriores úteis para comparação, sem acumular duplicatas sem finalidade.

Não generalizar Chrome para outros navegadores, conexão rápida para rede lenta nem inspeção do agente para teste com pessoas. Um iframe estreito permite avaliar composição nessa largura; não comprova comportamento de dispositivo móvel, toque ou teclado virtual. Reportar explicitamente esses limites quando relevantes. Comparações de desempenho entre sites devem incluir os mesmos recursos e condições; fontes externas não podem desaparecer do custo de uma das versões.
