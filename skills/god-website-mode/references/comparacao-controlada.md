# Comparação controlada com e sem GWM

Consultar somente quando o usuário pedir uma comparação entre processos ou versões. Este protocolo não acrescenta fases, registros ou aprovações à construção normal de um site. O coordenador do ensaio mantém os registros fora da saída pública; não entrega esta referência nem o restante da GWM ao controle.

## 1 · Preparar condições comparáveis

- Preservar o briefing literal, seus anexos e eventuais esclarecimentos, com data e versão. Enviar o mesmo conteúdo às duas execuções; acrescentar apenas a ativação da GWM ao braço que a utiliza.
- Registrar a hipótese comparada e os critérios de avaliação antes de observar os resultados. Restrições comuns devem vir do pedido ou das condições do ensaio: escopo, materiais, prazo, recursos e funcionamento. Não introduzir uma composição, paleta, tipografia ou direção de arte comum que o briefing não pediu.
- Registrar por braço: modelo e versão identificável, configuração disponível, versão/revisão da skill quando usada, runtime, ferramentas, navegador, rede, agentes, assets iniciais e orçamento de tempo. Distinguir disponibilidade de uso efetivo; indicar dados desconhecidos e diferenças que não puderam ser eliminadas.
- Fixar a mesma regra de início, encerramento e eventual rodada de correções, com orçamento explícito. Não conceder tempo extra silencioso. Se comparar versões da GWM, identificar as duas revisões e manter as demais condições equivalentes tanto quanto possível.
- O controle executa normalmente o pedido, usando suas capacidades habituais, inclusive planejamento, agentes, testes e revisão próprios. Não solicitar uma solução genérica, proibir boas práticas ou enfraquecê-lo para favorecer a GWM.

## 2 · Separar contextos e acompanhar intervenções

- Iniciar contextos independentes e diretórios separados a partir dos mesmos materiais iniciais. Um controle que herdou a GWM ou a solução concorrente não é um contexto independente; reiniciar ou registrar essa exposição como limitação.
- Não repassar ao controle instruções, critérios internos, catálogos, decisões de design, código ou correções derivados da GWM. Também não repassar a solução do controle ao outro braço durante a construção.
- O coordenador pode distribuir fatos comuns e resolver infraestrutura, sem dirigir a estética ou completar a solução de um braço. Registrar o conteúdo, destinatários, horário e efeito de cada intervenção; esclarecimentos comuns chegam aos dois.
- Registrar recursos compartilhados: assets, código inicial, ferramentas, servidor, cache, revisor e instruções adicionais. Se algo foi produzido por um braço e depois aproveitado no outro, identificá-lo como transferência, com momento e origem.
- **Revisão interna natural:** avaliação que cada execução inicia dentro de seu próprio processo, incluindo seus agentes revisores. Preservá-la nos dois braços e registrar quando ocorreu; a revisão interna da GWM faz parte do tratamento comparado.
- **Revisão externa:** intervenção do coordenador, usuário ou avaliador do ensaio sobre o resultado, inclusive quando o coordenador altera diretamente os arquivos. Ter construtores separados não torna essa intervenção interna nem elimina sua influência.

## 3 · Preservar a primeira versão navegável

- Definir previamente o marco navegável: site servido, rota principal acessível e fluxo principal disponível para tentativa, mesmo que apresente defeitos. Se o marco não for atingido dentro do orçamento, registrar a falha e preservar o estado alcançado.
- Ao atingir esse marco, preservar **V1**, antes de qualquer revisão ou correção externa. Não aperfeiçoar o resultado para então chamá-lo de primeira versão. Registrar quais revisões internas já ocorreram; as posteriores continuam permitidas e ficam identificadas.
- Guardar uma cópia imutável e recuperável do código, assets e saída servida, com revisão ou hash verificável, horário e comando de execução. Um hash sem os arquivos correspondentes não preserva a versão; URL mutável e relato de memória também não.
- Fazer capturas vinculadas à V1 somente se a ferramenta estiver disponível, anotando viewport e estado. Sem captura, preservar os arquivos e declarar a limitação visual; não inventar evidência nem bloquear o ensaio apenas por isso.
- Congelar a V1 dos dois braços antes de iniciar a avaliação externa ou distribuir seus achados. Trabalhar depois em novas cópias/revisões, sem sobrescrever V1. Se houve edição externa antes do congelamento, registrar a violação e não reconstruir retroativamente uma V1 suposta.

## 4 · Fazer duas leituras do resultado

1. **Primeira entrega:** aplicar a mesma bateria às duas V1 preservadas, sem editar durante a leitura. Registrar resultados e limitações por caso, inclusive falhas que impeçam completar um fluxo.
2. **Entrega final:** após o trabalho restante e as correções permitidas, preservar **VF** com o mesmo método e repetir a mesma bateria nos dois braços. Informar se VF recebeu revisão externa; se não houve alteração, VF pode apontar para a V1.

A bateria comum avalia o pedido e o comportamento observável: conteúdo, composição, responsividade, fluxo principal, estados, teclado e recursos. Fixar os mesmos viewports, dados, navegadores, cache e critérios aplicáveis. Não transformar o cumprimento das fichas da GWM em critério de qualidade do controle. A matriz de verificação pode apoiar o avaliador, sem ser enviada como treinamento ao construtor do controle.

Concluir e registrar cada rodada antes de corrigir. Se uma descoberta exigir um novo caso, aplicá-lo simetricamente às versões preservadas e marcar que foi acrescentado depois. Quando houver feedback externo, usar a mesma regra e orçamento de revisão, com achados específicos de cada site; não transferir a solução do concorrente.

Para cada correção, registrar quem encontrou o problema, quem sugeriu a solução, quem a implementou, revisão anterior/posterior e rechecagem. Separar melhorias naturais do processo das melhorias após ajuda externa. Se um mesmo avaliador viu os dois sites, informar isso; apresentação com rótulos neutros pode reduzir preferência, mas só declarar avaliação cega se ela realmente ocorreu.

## 5 · Medir tempo e esforço sem misturá-los

Registrar início e fim dos intervalos por participante, braço e atividade. Usar categorias consistentes:

| Atividade | O que incluir |
| --- | --- |
| Construção | Concepção, conteúdo, implementação e correções, identificando sua origem |
| Registro do processo | Documentação e registros exigidos pelo processo usado, inclusive GWM |
| Revisão interna | Testes e inspeções iniciados pelo próprio braço |
| Revisão externa | Avaliação e orientação do coordenador ou avaliador do ensaio |
| Esperas | Inicialização, execução de ferramentas, filas, rede e bloqueios, com motivo |
| Publicação | Empacotamento, envio e disponibilização do resultado |
| Registro do ensaio | Congelamento, hashes, medições e relatório desta comparação |

Apresentar tempo decorrido até V1 e VF a partir dos horários reais, além do esforço por atividade. Não somar durações de agentes paralelos como se fossem tempo de relógio. Registrar sobreposições; separar esforço acumulado de duração total. Identificar esperas compartilhadas e o custo comum do ensaio, sem atribuí-los integralmente a ambos nem escondê-los no custo da GWM. Se o histórico não permitir uma medida, informar “não medido”, sem estimar precisão inexistente.

## 6 · Relatar o que o ensaio permite concluir

- Identificar briefing, condições, V1/VF e evidências. Comparar primeira e final separadamente, destacando defeitos, correções, diferenças de recursos e ajuda recebida.
- Contextos separados sustentam apenas a separação observada. Não afirmar “sem contaminação” sem rastreio das entradas, intervenções e recursos compartilhados; informar lacunas desse rastreio.
- Um par de sites descreve aquela execução. Não demonstra efeito causal geral, superioridade estável nem redução fixa de tempo. Repetições sob condições comparáveis são necessárias para avaliar variação e sustentar afirmações mais amplas.
- Se só sobreviveram versões revisadas pelo mesmo coordenador, comparar essas entregas finais e declarar a influência compartilhada. Sem V1 preservada, não atribuir as diferenças finais exclusivamente à skill nem afirmar como eram as primeiras entregas.
