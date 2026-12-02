# GOD WEBSITE MOD — PARÂMETROS MESTRES DE CRIAÇÃO ORIGINAL

**Versão:** 1.0 · **Idioma de instrução:** português · **Formato:** especificação operacional para agentes · **Catálogo:** 568 parâmetros identificados.

## DIRETIVA DE EXECUÇÃO

Conceba e construa o website como seu autor original. Resolva a ideia, a direção de arte, a arquitetura da informação, a narrativa, a composição, a tipografia, as cores, as imagens, os componentes, as interações e a implementação como decisões de um único projeto. A saída deve ser um projeto concreto, com identidade própria, conteúdo completo e funcionamento verificável.

Este documento é o catálogo de decisões da criação. Ele não exige URL de referência, comparação com site de terceiros ou reprodução de um template. O objetivo é fornecer aos agentes a precisão necessária para transformar uma intenção em um website inteiramente resolvido.

### Regras de execução obrigatórias

1. **Resolver antes de repetir.** Toda decisão visual deriva do contexto, de uma relação de composição ou de uma função. Um preset só entra quando responde ao projeto.
2. **Produzir o objeto inteiro.** Imagem, texto, dados, interação e acabamento fazem parte do componente. Um título dentro de uma caixa vazia não equivale a uma seção pronta.
3. **Decidir com autonomia dentro do escopo.** Use os dados disponíveis, assuma escolhas reversíveis quando necessário e registre hipóteses. Só trate como bloqueio aquilo que realmente impede a execução correta.
4. **Manter um projeto compartilhado.** Todos os agentes consomem a mesma versão das decisões. Tipografia, conteúdo, mídia e layout precisam funcionar juntos na mesma tela.
5. **Materializar decisões.** Substitua “elegante”, “premium”, “impactante” ou “moderno” por valores, relações, arquivos e comportamentos observáveis.
6. **Preencher demonstrações.** Se um protótipo precisa de conteúdo demonstrativo, entregue textos plausíveis, nomes, contexto, imagens e estados completos, com identificação demonstrativa. A identificação acompanha o conteúdo; não ocupa o lugar dele.
7. **Verificar no resultado renderizado.** Código válido, build concluído e checklist marcado são evidências técnicas parciais. A composição precisa ser vista e os fluxos precisam ser executados.
8. **Separar proposta de comprovação.** Um objetivo de design é uma intenção; uma escolha de parâmetro é uma decisão; um resultado observado é uma evidência. Nenhuma dessas categorias se converte automaticamente na outra.
9. **Preservar o conteúdo do produto.** Termos de implementação, IDs, critérios de QA, decisões de agente e notas internas ficam nos arquivos de trabalho. A página mostra o que ajuda o visitante.
10. **Concluir o escopo real.** Todas as páginas, seções, ativos e estados previstos precisam estar presentes. Itens condicionais sem utilidade recebem `not_applicable` com motivo, sem criar seções extras para satisfazer o catálogo.

## 0. ROTEAMENTO DOS AGENTES

O número de processos é uma decisão do ambiente. Os papéis abaixo podem ser executados em paralelo ou sequencialmente; a responsabilidade por cada decisão permanece explícita.

| Agente / papel | Domínios que precisa ler | Entrega concreta | Limite de responsabilidade |
| --- | --- | --- | --- |
| Orquestrador / diretor do projeto | Diretiva, contrato comum, CON, ORQ, gates finais | Escopo, conceito escolhido, versão compartilhada, dependências e resolução de conflitos | Não substitui evidência visual por preferência própria nem reescreve todos os domínios silenciosamente. |
| Estrategista de conteúdo e narrativa | CON, NAR, CPY | Perguntas do público, sequência da página, textos finais e destinos das ações | Não escolhe tamanhos de fonte para compensar conteúdo que não foi editado. |
| Diretor de arte / compositor | ART, COM, mecanismos de composição | Tese visual, silhueta da página, assinatura, relações espaciais e mapa de mídia | Não define dados de negócio inexistentes para preencher a composição. |
| Especialista em tipografia | TIP, textos de CPY, larguras de COM/RSP | Famílias carregáveis, pesos, escalas, métricas e quebras relevantes | Não reescreve a proposta de valor nem altera a hierarquia narrativa por conta própria. |
| Especialista em cor e acabamento | COR, SUP, estados CTL/MOT | Tokens semânticos, materiais, contrastes, bordas, raios, sombras e estados | Não aplica uma estética padrão a todos os projetos. |
| Produtor de mídia e dados demonstrativos | ART, MID, DEM | Arquivos existentes, recortes, variantes e conteúdo demonstrativo completo | Não entrega caminhos fictícios nem apresenta ilustração como evidência real. |
| Arquiteto de componentes | CMP, CTL, COM, RSP | Anatomia, variantes e estados dos componentes necessários | Não transforma toda seção em uma grade uniforme de cards. |
| Especialista em interação | MOT, RSP, CTL | Estados, gatilhos, tempos, curvas, interrupções e alternativa sem movimento | Não cria efeitos que escondam o conteúdo ou prejudiquem a tarefa. |
| Integrador / construtor | Contrato escolhido, ENG e domínios dos componentes | Código, ativos, rotas, dados e comportamento da aplicação | Não substitui uma decisão difícil por uma versão mais simples sem registrar a alteração. |
| Revisor de qualidade | VAL, gates e regiões modificadas | Evidências, defeitos localizados, correções exigidas e resultado final | Não altera o conceito enquanto testa; encaminha conflito ao dono da decisão. |

### Ordem de resolução

| Fase | Entradas mínimas | Decisões exigidas | Condição para avançar |
| --- | --- | --- | --- |
| 01 · Contexto | Pedido, negócio/produto, materiais disponíveis | Escopo, público, ação, restrições e conteúdo conhecido | Lacunas classificadas; tarefas independentes liberadas. |
| 02 · Concepção | Contexto resolvido | Tese criativa, unidade de valor, protagonista visual, narrativa e direção | Escolha explicitada em decisões de forma, mídia e linguagem. |
| 03 · Sistema | Concepção, conteúdo representativo | Tipografia, paleta, grade, espaço, acabamento e regras de componentes | Amostra renderizada com conteúdo e mídia representativos. |
| 04 · Composição | Sistema e conteúdo real ou demo completo | Todas as seções e páginas, relações entre elas e transformações mobile | Nenhuma região depende de um bloco vazio ou de um “depois preenche”. |
| 05 · Construção | Composição consolidada | Código, ativos, interações, rotas e estados | Projeto executável com fluxos completos no escopo. |
| 06 · Verificação | Projeto renderizado | Inspeção visual, teclado/toque, conteúdo, mídia, estados e regressões | Gates passam ou há pendência real descrita sem alegação de conclusão indevida. |

O esqueleto técnico pode ser preparado enquanto os especialistas trabalham. A composição final só incorpora decisões já resolvidas. Uma troca posterior de fonte, texto, mídia ou proporção exige revisar as regiões dependentes.

## 1. CONTRATO COMUM DOS PARÂMETROS

### Registro mínimo de cada decisão

| Campo | Tipo | Conteúdo exigido |
| --- | --- | --- |
| `catalog_id` | string | ID do parâmetro no catálogo, como `TIP-016`. |
| `decision_id` | string única no projeto | Instância concreta, como `home.hero.title.display-size`; um parâmetro pode originar várias decisões. |
| `applies` | boolean | Se a decisão é necessária para o escopo atual. |
| `owner` | string | Papel responsável por resolver o valor. |
| `depends_on` | lista de referências | Cada referência contém `decision_id` e a `revision` consumida. |
| `value` | valor tipado | Escolha concreta; valor numérico inclui unidade e contexto. |
| `status` | enum | `pending`, `decided`, `implemented`, `verified`, `blocked` ou `not_applicable`. |
| `origin` | enum | `user_input`, `project_decision`, `content_fact`, `demo_data` ou `runtime_observation`. |
| `scope` | objeto | Páginas, componentes, larguras, temas e estados afetados. |
| `decision_note` | frase curta | Justificativa útil à coordenação; não exige registrar raciocínio interno detalhado. |
| `acceptance` | lista | Condições observáveis para considerar a decisão executada. |
| `evidence` | lista | Arquivo, captura, teste ou inspeção efetivamente disponível. |
| `revision` | inteiro | Versão da decisão que o implementador e o revisor estão usando. |
| `verified_against` | objeto | Revisão da decisão e revisões das dependências efetivamente verificadas. |

### Estado de uma decisão

- `pending`: faltam dados ou uma escolha; o agente responsável precisa resolver.
- `decided`: há valor concreto e dependências compatíveis.
- `implemented`: o valor existe no projeto executável.
- `verified`: o comportamento ou aspecto foi conferido no contexto previsto.
- `blocked`: uma dependência concreta impede a resolução ou a execução; registrar a dependência e liberar trabalho independente.
- `not_applicable`: a função não existe neste projeto; o motivo está registrado.

`status` determina o estado da decisão. `value: null` é válido quando o tipo permite ausência e essa ausência foi deliberadamente escolhida, com justificativa. Nesse caso, a decisão pode ser `decided`, `implemented` ou `verified`, conforme sua execução. Quando a função inteira não se aplica, registrar `applies: false`, `status: not_applicable` e motivo. Valor não resolvido usa `status: pending`; um `null` isolado não comprova resolução. Faixas de tamanho, opções de composição e exemplos deste documento são entradas para resolver; a especificação final precisa escolher os valores usados.

`applies: false` exige `status: not_applicable`; `applies: true` usa um dos demais estados. Uma decisão `verified` exige evidência efetiva do escopo e da revisão avaliados. Referências a N/A nas tabelas correspondem ao valor canônico `not_applicable`.

Quando uma dependência muda, revisar os consumidores atingidos. A verificação anterior não aprova automaticamente a nova combinação de versões; manter a evidência antiga como histórico e executar a verificação pertinente à alteração.

### Dependências que precisam ser preservadas

| Mudança | Revalidar |
| --- | --- |
| Família, arquivo ou peso de fonte | Larguras, quebras, altura, baseline, controles e posição das seções seguintes. |
| Texto de título ou CTA | Silhueta do bloco, número de linhas, agrupamento, largura do controle e versões mobile. |
| Imagem, vídeo ou recorte | Ponto focal, contraste, proporção, carga visual, altura e legibilidade de sobreposição. |
| Cor de fundo ou superfície | Texto, ícones, bordas, foco e estados interativos no contexto alterado. |
| Grade ou largura do contêiner | Todos os filhos, as imagens responsivas, o fluxo e os pontos de quebra. |
| Ordem narrativa | Dependências de informação, contexto de CTA, âncoras e navegação. |
| Estado ou integração | Feedback, loading, erro, persistência e conteúdo dinâmico relacionado. |

### Precedência para resolver conflitos

1. Pedido e restrições explícitas do usuário aplicáveis à tarefa.
2. Fatos do negócio e requisitos funcionais confirmados.
3. Tese e decisões escolhidas para este projeto.
4. Sistema visual e contratos de componentes da mesma versão.
5. Hipóteses e sugestões condicionais do catálogo.
6. Conveniência da implementação ou padrão da biblioteca utilizada.

Um agente pode propor revisão de uma decisão. A revisão identifica o motivo, os campos alterados e as dependências afetadas. O integrador aplica a versão nova de forma coerente; não mistura duas direções por seção.

## 2. MOTOR DE CONCEPÇÃO PARAMÉTRICA

### 2.1 Resolver o projeto em variáveis de alto nível

| Variável | Valores possíveis / resolução | Consequência obrigatória na construção |
| --- | --- | --- |
| `site.purpose` | Apresentação, venda, publicação, exploração, comparação, tarefa ou combinação com prioridade explícita. | Determina a narrativa, a navegação e a posição das ações. |
| `site.protagonist` | Produto, uso, pessoa, trabalho, texto, dado, processo, ferramenta ou ambiente. | Determina o maior investimento de atenção e de produção visual. |
| `site.visual_thesis` | Uma relação específica entre o assunto e a forma. | Deve produzir decisões de composição, tipografia e mídia. |
| `site.reading_mode` | Varredura, leitura contínua, exploração visual, comparação ou execução. | Determina largura de texto, densidade, agrupamento e interação. |
| `site.expression_axes` | Poucos eixos pertinentes, cada um associado a propriedades visuais. | Cada posição altera parâmetros concretos; não basta nomear uma personalidade. |
| `site.signature` | Um gesto ou uma família de relações reconhecíveis no contexto do projeto. | Aparece onde tem função, com variação adequada à escala. |
| `site.information_density` | Distribuição por seção e não um único número para todo o site. | Define quantidade de unidades por tela e áreas de repouso. |
| `site.composition_logic` | Regras de alinhamento, proporção, dominância e continuidade. | Conecta seções diferentes sem exigir silhuetas idênticas. |
| `site.media_logic` | Evidência, demonstração, ambiente ou expressão por região. | Define os ativos que precisam ser produzidos e seus recortes. |
| `site.motion_logic` | Resposta, orientação, continuidade, demonstração ou ausência de movimento. | Define quais elementos se movem, quando e por qual razão. |

### 2.2 Exploração interna antes da escolha

Quando o pedido permitir concepção, formar um pequeno conjunto de hipóteses de direção. Cada hipótese registra protagonista, silhueta inicial, organização de leitura, tratamento de mídia e gesto de identidade. Não produzir várias páginas completas apenas para cumprir essa etapa.

Comparar hipóteses pelo encaixe no conteúdo e na tarefa. Duas opções que mudam somente cor e fonte pertencem à mesma hipótese estrutural. Selecionar a direção executável que torne o assunto específico e resolva a decisão do visitante. Consolidar a escolhida e prosseguir sem depender de aprovação para cada valor reversível.

### 2.3 Converter linguagem estética em decisões

| Entrada verbal | Parâmetros que precisam receber valor | Evidência de resolução |
| --- | --- | --- |
| “Editorial” | Largura de leitura, relação título–legenda–imagem, numeração, hierarquia, ritmo e encadeamento. | Uma seção longa e uma seção curta mantêm a mesma lógica editorial com conteúdo real. |
| “Preciso” | Grade, alinhamentos, comportamento numérico, terminologia, estados e consistência de detalhes. | Valores, legendas, controles e linhas têm relações verificáveis. |
| “Expressivo” | Protagonista, contraste de escala, amplitude cromática, gesto tipográfico ou mídia com presença. | A expressão se concentra em decisões reconhecíveis e deixa a tarefa utilizável. |
| “Reservado” | Distribuição de acentos, frequência de ornamentação, escala, contraste e ritmo. | A contenção preserva identidade por proporção, material ou tipografia, sem virar ausência de decisão. |
| “Humano” | Autoria, presença de pessoas, linguagem, cenas de uso, contato e contexto dos relatos. | As pessoas e falas têm função, proveniência ou identificação demo. |
| “Tecnológico” | Mecanismo demonstrado, interface, dados, estrutura de informação e feedback. | A ideia é sustentada por algo que o visitante consegue compreender ou usar. |
| “Luxuoso” | Qualidade da matéria visual, edição de conteúdo, proporção, detalhamento e espaço. | O tratamento decorre do produto e do público; nenhuma cor ou fonte é obrigatória só pelo adjetivo. |

### 2.4 Ficha obrigatória de cada seção

| Campo | Resolução exigida |
| --- | --- |
| `section.id` | Identificador estável da região. |
| `section.question` | Pergunta ou tarefa do visitante que a região resolve. |
| `section.contribution` | Informação nova que a região acrescenta à narrativa. |
| `section.protagonist` | Elemento que deve receber a primeira atenção dentro da seção. |
| `section.content` | Texto, itens, dados, imagens e ações já escritos ou vinculados a produção concreta. |
| `section.layout` | Modelo de fluxo, colunas, proporções, alinhamento, largura útil e agrupamentos. |
| `section.density` | Quantidade de unidades de leitura e sua distribuição espacial. |
| `section.surface` | Fundo, separação, bordas, materiais e contraste. |
| `section.typography` | Papéis tipográficos, medidas e intenção de quebra dos títulos críticos. |
| `section.media` | Arquivos, função, enquadramento, proporção, ponto focal e variantes. |
| `section.interaction` | Estados e ações necessários, ou ausência explícita de interação. |
| `section.responsive` | O que muda de posição, dimensão, visibilidade ou comportamento. |
| `section.previous_relation` | Relação informativa e visual com a seção anterior. |
| `section.next_relation` | Preparação para o próximo trecho da narrativa. |
| `section.acceptance` | Critérios de conteúdo, composição e funcionamento desta região. |

Nenhuma seção é aprovada apenas pelo nome do padrão usado. “Hero”, “bento”, “depoimentos”, “features” e “CTA” são categorias; a ficha precisa resolver a anatomia específica.

### 2.5 Geometria implementável

Estas relações são condicionais ao modelo escolhido. O primeiro exemplo descreve um contêiner centralizado com margens simétricas. Em composições assimétricas, resolver as margens esquerda e direita separadamente e posicionar o conteúdo pela âncora escolhida. Sangrias e elementos fora da grade recebem regras próprias; não recentralizar automaticamente uma composição autoral.

```text
V = largura disponível do viewport ou do contêiner pai
M = margem lateral mínima apropriada à largura atual
Cmax = limite de largura do conteúdo definido pelo projeto
C = min(Cmax, V - 2M)
X = (V - C) / 2

Para um contêiner assimétrico:
Me, Md = margens esquerda e direita escolhidas
C = min(Cmax, V - Me - Md)
X = ancora_horizontal_resolvida_pelo_projeto

n = número de colunas decidido pelo conteúdo
g = intervalo entre colunas
w_coluna = (C - (n - 1)g) / n

s = número de colunas ocupadas por um elemento
w_elemento = s * w_coluna + (s - 1)g

r = largura / altura da caixa de mídia
h_midia = w_midia / r

B = unidade espacial escolhida para a escala principal
espacamento = B * multiplicador_da_funcao
excecao_optica = valor local registrado quando a composição exigir
```

Para duas colunas assimétricas, resolver a proporção pelo conteúdo. Exemplos de relações candidatas como 1:1, 2:3 ou 1:2 são opções de estudo; a escolha final precisa caber com o título, a mídia e a ação reais.

Para uma escala fluida entre duas larguras:

```text
v0, v1 = larguras de início e fim da interpolação
s0, s1 = tamanhos escolhidos nessas larguras
t = limitar((V - v0) / (v1 - v0), 0, 1)
s(V) = s0 + t * (s1 - s0)
```

Converter a relação para unidades adequadas ao navegador, preservando ampliação e limites. Medir o comportamento em larguras intermediárias; não validar apenas os extremos.

Condições dos cálculos: `n` é inteiro positivo; `1 ≤ s ≤ n`; `r > 0`; `v1 > v0`; e a largura disponível comporta margens, gaps e mínimos dos itens. Quando não comportar, alterar arranjo ou breakpoint em vez de gerar medidas negativas ou comprimir conteúdo sem limite.

### 2.6 Mapa de ritmo da página

Registrar, por seção, protagonista, eixo de alinhamento, fundo, densidade, escala dominante, proporção de mídia e tipo de interação. Revisar a sequência inteira em uma captura longa e depois em capturas por trecho.

Uma repetição estrutural pode ser correta para catálogo, comparação ou série editorial. Quando três regiões consecutivas usam a mesma silhueta sem necessidade de comparação, abrir uma revisão de composição: verificar se houve escolha autoral ou repetição por conveniência. A revisão resolve a causa; não exige variação aleatória.

### 2.7 Interdependência entre texto e espaço

1. O conteúdo entrega mensagem, hierarquia e texto representativo.
2. A composição entrega área, prioridade e relação com imagem/ação.
3. A tipografia entrega família, escala e métricas.
4. A renderização revela a silhueta real.
5. Ajustar o menor conjunto de decisões necessário para preservar mensagem e composição.

O título pode mudar em edição conjunta quando isso melhora a mensagem. A fonte não deve encolher automaticamente para esconder um texto mal resolvido; o texto não deve perder informação essencial para caber em uma caixa arbitrária.

## 3. MAPA DO CATÁLOGO

| Família | Domínio | Parâmetros | Intervalo |
| --- | --- | ---: | --- |
| CON | Concepção e critérios do projeto | 26 | CON-001 a CON-026 |
| ART | Direção de arte | 26 | ART-001 a ART-026 |
| NAR | Narrativa e relações entre seções | 26 | NAR-001 a NAR-026 |
| COM | Composição e layout autoral | 26 | COM-001 a COM-026 |
| ORQ | Coordenação dos agentes | 26 | ORQ-001 a ORQ-026 |
| TIP | Engenharia tipográfica | 42 | TIP-001 a TIP-042 |
| COR | Paleta por função e contraste | 40 | COR-001 a COR-040 |
| SUP | Superfícies e acabamento | 34 | SUP-001 a SUP-034 |
| CTL | Navegação, ações e formulários | 34 | CTL-001 a CTL-034 |
| CPY | Conteúdo, títulos e microcopy | 36 | CPY-001 a CPY-036 |
| DEM | Demonstrações completas | 28 | DEM-001 a DEM-028 |
| MID | Mídia e produção de ativos | 44 | MID-001 a MID-044 |
| CMP | Componentes editoriais completos | 36 | CMP-001 a CMP-036 |
| RSP | Responsividade | 36 | RSP-001 a RSP-036 |
| MOT | Movimento e interação | 36 | MOT-001 a MOT-036 |
| ENG | Construção e funcionamento | 36 | ENG-001 a ENG-036 |
| VAL | Verificação e entrega | 36 | VAL-001 a VAL-036 |

Leia a diretiva e o contrato comum em todos os papéis. Depois, carregue os domínios atribuídos e as dependências do componente em trabalho. O catálogo é modular dentro deste arquivo: não é necessário levar todas as tabelas para cada subtarefa.



---

## Parâmetros de concepção original e coordenação criativa

Este módulo orienta a criação de websites originais. As opções, escalas e quantidades abaixo são instrumentos de decisão do projeto, não benchmarks de mercado. O orquestrador registra o valor escolhido, a razão, as dependências e o responsável no contrato do projeto. Campos de decisão e testes ficam nos artefatos de trabalho; o site apresenta apenas o conteúdo útil a seus visitantes.

**Domínios de decisão:** CON = concepção; ART = direção de arte; NAR = arquitetura narrativa; COM = composição; ORQ = coordenação. O diretor de criação decide a tese e a linguagem; o estrategista resolve a prioridade do visitante; o compositor transforma essas decisões em relações espaciais; os especialistas propõem soluções em seus domínios; o integrador responde pelo comportamento implementado. Em equipes menores, uma pessoa ou agente pode acumular papéis sem apagar a responsabilidade de cada decisão.

### CON · Concepção e critérios do projeto

| ID | Parâmetro/tipo | Regra de resolução/valor | Teste de aceitação |
|---|---|---|---|
| CON-001 | Decisão principal / frase | O estrategista registra a decisão que o visitante deverá conseguir tomar: contratar um serviço específico, explorar uma coleção, comparar alternativas, concluir uma tarefa ou outra ação delimitada. Inclui o que a pessoa precisa saber antes. | A frase nomeia uma ação e seu objeto; duas páginas com objetivos diferentes não recebem automaticamente a mesma arquitetura. |
| CON-002 | Situação de chegada / conjunto de cenários | Mapear de um a três cenários prioritários com origem, informação prévia, urgência e dispositivo provável. O orquestrador escolhe um cenário primário quando existirem conflitos. | O hero e o primeiro caminho de navegação respondem ao cenário primário; cada cenário adicional possui uma entrada identificável. |
| CON-003 | Trabalho concreto do visitante / tarefa | Descrever o resultado externo que a pessoa busca, usando verbo e circunstância: selecionar uma peça para um espaço pequeno, avaliar uma equipe para um contrato ou encontrar uma instrução. | A tarefa pode ser observada em uma sessão; expressões como conhecer melhor ou encantar o público são substituídas por ações verificáveis. |
| CON-004 | Fricção dominante / diagnóstico | Escolher a dificuldade principal comprovada ou assumida provisoriamente: compreender a oferta, acreditar, comparar, imaginar uso, encontrar informação ou executar. O estrategista associa a dificuldade à evidência disponível. | A primeira decisão estrutural reduz essa dificuldade; a equipe consegue mostrar o bloco ou fluxo responsável por isso. |
| CON-005 | Estado de conhecimento / escala ordinal | Classificar o conhecimento necessário ao uso como iniciante, intermediário ou especializado por segmento; especificar os termos já conhecidos. Resolver pela linguagem do público e pelos materiais fornecidos. | O conteúdo não exige um conceito antes de apresentá-lo, exceto para públicos explicitamente especializados naquele conceito. |
| CON-006 | Consequência da ação / perfil | Registrar esforço, reversibilidade, compromisso financeiro e tempo associado à ação. Uma exploração livre pode tolerar descoberta; uma contratação de alto compromisso pede informações adequadas antes do fechamento. | A quantidade e a posição de informação justificam o compromisso solicitado; o CTA não exige uma decisão que a página ainda não preparou. |
| CON-007 | Papel comercial da página / enumeração | Definir se a página abre interesse, qualifica, demonstra, compara, fecha, retém ou dá suporte. Permitir função secundária com prioridade menor, decidida pelo estrategista. | A função principal é reconhecível pela estrutura e pela ação dominante; a função secundária não ocupa o primeiro ponto de atenção sem justificativa. |
| CON-008 | Unidade de valor / objeto | Identificar aquilo que merece destaque visual: produto físico, interface, resultado, processo, repertório, pessoa ou acesso. Depende da oferta real e dos ativos disponíveis. | A composição principal mostra ou torna compreensível essa unidade; um ornamento não substitui o objeto central sem decisão explícita. |
| CON-009 | Inventário de matéria-prima / registro | Listar conteúdo, imagens, interfaces, objetos, resultados, documentos e pessoas disponíveis. Classificar cada item por utilidade narrativa e possibilidade de uso no projeto. | Toda seção que depende de material possui um item existente ou uma tarefa concreta de produção, com responsável e formato. |
| CON-010 | Limites de afirmação / mapa | Separar fatos comprovados, interpretações e conteúdo demonstrativo. O responsável pelo conteúdo informa o que pode sustentar uma promessa, um selo ou um resultado. | Nenhum elemento visual converte uma hipótese ou demonstração em prova real; a alegação principal tem material que a sustente. |
| CON-011 | Tese criativa / sentença causal | O diretor de criação formula uma ideia que liga tema, comportamento e forma: apresentar um arquivo como exploração de peças ou um serviço como sequência de decisões. A tese deve produzir decisões espaciais e editoriais. | A equipe deriva pelo menos três escolhas observáveis da tese; uma frase que só enumera qualidades estéticas é refeita. |
| CON-012 | Traço de reconhecimento / assinatura | Escolher um recurso que possa reaparecer com variação: recorte, proporção, gesto tipográfico, relação entre imagem e legenda, ritmo ou objeto. A escolha depende da tese, não de um preset fixo. | O recurso aparece em lugares relevantes e em pelo menos dois formatos do projeto sem depender exclusivamente de um logotipo. |
| CON-013 | Campo de exploração / distribuição | Definir onde a autoria pode ser mais evidente e onde a familiaridade deve facilitar a tarefa. O diretor de criação distribui liberdade entre hero, navegação, conteúdo, transações e rodapé. | A proposta declara quais regiões exploram formas novas e demonstra que as ações essenciais continuam identificáveis. |
| CON-014 | Diferenciação útil / critério | Escolher o aspecto que precisa ser distinguível entre alternativas: seleção, abordagem, processo, profundidade, autoria ou uso. A diferença deve ter manifestação concreta no conteúdo. | Ao retirar os nomes de marca de uma tela, permanece ao menos uma característica específica da oferta ou da abordagem. |
| CON-015 | Referências conceituais / coleção comentada | Reunir influências de disciplinas pertinentes, como editorial, arquitetura, fotografia, sinalização ou produto. Para cada influência, registrar a relação abstrata aproveitada, sem adotar uma composição pronta como projeto. | Cada referência produz uma regra de decisão original; a proposta pode explicar sua construção sem depender de reproduzir uma tela de outra marca. |
| CON-016 | Convenções do contexto / mapa | O estrategista identifica convenções que ajudam a reconhecer a categoria e convenções que podem ser reinterpretadas. Justificar com tarefa e compreensão, não com gosto isolado. | Os elementos essenciais à orientação aparecem onde podem ser encontrados; as alterações têm uma finalidade descrita e são verificadas no protótipo. |
| CON-017 | Personalidade operacional / eixos | Escolher posições em eixos relevantes, como reservado–expressivo, documental–imaginativo ou concentrado–expansivo. Traduzir cada posição em frequência de recursos e comportamento. | Cada eixo altera pelo menos uma decisão de composição, mídia ou linguagem; palavras de personalidade sem efeito implementável são descartadas. |
| CON-018 | Energia da experiência / curva | Planejar a intensidade perceptiva ao longo da visita: entrada forte e leitura calma, crescimento gradual ou alternância. O diretor de criação relaciona intensidade a conteúdo, escala e movimento. | A curva pode ser desenhada por seção e corresponde a mudanças visíveis; todas as dobras não competem com a mesma intensidade. |
| CON-019 | Distância institucional / escolha | Decidir se a marca aparece como pessoa, equipe, instituição, plataforma ou publicação. A escolha afeta autoria, imagens, assinatura, contato e voz. | A apresentação de quem responde pela oferta é consistente; fotos, nomes e linguagem não sugerem organizações ou pessoas inexistentes. |
| CON-020 | Horizonte de conteúdo / previsão | Registrar como o conteúdo deverá crescer: poucos projetos selecionados, catálogo extenso, publicação frequente ou serviço estável. O compositor projeta para esse padrão de crescimento. | A proposta comporta a próxima atualização provável sem exigir refazer toda a arquitetura ou repetir um módulo inadequado. |
| CON-021 | Custo de manutenção criativa / orçamento | Definir quanto trabalho editorial e visual a equipe consegue sustentar por atualização. Escolher componentes e formatos de mídia compatíveis com esse recurso. | Existe um exemplo de atualização executável pela equipe prevista; a direção de arte não depende de uma produção indisponível para cada novo item. |
| CON-022 | Dependências externas / lista crítica | Mapear decisões que dependem de fotos, identidade, catálogo, integração, tradução ou validação do negócio. O orquestrador distingue bloqueio real de questão que admite hipótese reversível. | Cada dependência tem responsável e alternativa de trabalho; a equipe não paralisa decisões independentes nem transforma lacunas em fatos. |
| CON-023 | Restrições de expressão / contrato | Registrar limitações de identidade, linguagem, tecnologia, conteúdo e contextos de uso. Separar obrigação real de preferência e de hipótese para permitir escolhas conscientes. | Cada restrição possui origem e consequência; a direção de arte demonstra liberdade dentro dos limites em vez de aplicar uma estética universal. |
| CON-024 | Critério de escolha entre conceitos / matriz | O diretor de criação escolhe critérios ligados ao projeto: adequação à tarefa, especificidade, viabilidade, capacidade de expansão e qualidade compositiva. Pesos podem mudar conforme o contexto. | A escolha final explica quais ganhos justificam os custos; uma alternativa não vence apenas por ser a mais familiar ao implementador. |
| CON-025 | Experimento de conceito / protótipo curto | Materializar a tese em um trecho que contenha o problema mais difícil, como hero com produto, trecho editorial denso ou galeria. O teste antecede a expansão para todas as páginas. | O protótipo confirma que a tese produz uma experiência utilizável com conteúdo representativo e em uma largura estreita. |
| CON-026 | Hipótese de valor do design / registro | Escrever qual efeito se espera da decisão criativa e como será observado: compreensão da oferta, descoberta de projetos, leitura de instruções ou início de contato. Tratar o efeito como hipótese até existir evidência. | A hipótese aponta um comportamento observável; a equipe não declara aumento de conversão com base apenas na própria preferência visual. |

### ART · Direção de arte e sistema de expressão

| ID | Parâmetro/tipo | Regra de resolução/valor | Teste de aceitação |
|---|---|---|---|
| ART-001 | Vocabulário formal / conjunto | O diretor de arte escolhe formas, materiais e relações coerentes com a tese: planos contínuos, molduras, objetos isolados, fragmentos editoriais ou outras possibilidades. Registrar onde cada recurso tem função. | Dois componentes diferentes compartilham uma relação formal reconhecível sem precisarem ter a mesma silhueta. |
| ART-002 | Regime de imagem / enumeração | Definir se a mídia atua como evidência, demonstração, ambientação, metáfora ou exploração estética por seção. O conteúdo determina a função; a direção de arte resolve sua expressão. | A legenda, a posição e o tratamento deixam compreensível o papel da imagem; uma metáfora não é apresentada como registro factual. |
| ART-003 | Direção de produção de mídia / ficha | Cada mídia original recebe assunto, ação, enquadramento, distância, luz, ambiente, ponto focal, espaço para texto e uso previsto. Fotografias e imagens geradas recebem a mesma precisão de briefing. | Um produtor consegue criar o ativo sem inventar seu objetivo; o resultado funciona no recorte previsto antes de ser aprovado. |
| ART-004 | Perspectiva narrativa da câmera / escolha | Selecionar ponto de vista que ajude a entender o assunto: uso real, detalhe técnico, observador externo, primeira pessoa ou vista geral. Depende da dúvida que a mídia responde. | O ponto de vista revela a informação necessária; a equipe consegue nomear o que se perderia usando outro ângulo. |
| ART-005 | Distância entre mídia e marca / relação | Decidir quanto o tratamento visual da marca interfere na mídia: registro preservado, enquadramento autoral, composição gráfica ou transformação ilustrativa. Vincular ao grau de evidência necessário. | Detalhes que sustentam a mensagem permanecem visíveis; o tratamento não elimina a informação pela qual o ativo foi escolhido. |
| ART-006 | Continuidade de coleção / regras | Definir o que une imagens de uma mesma série: distância, escala do assunto, iluminação, fundo, orientação ou recorte. Escolher apenas as constantes úteis à coleção. | Três ativos da série parecem pertencer ao mesmo projeto e mantêm diferenças suficientes para representar seus assuntos. |
| ART-007 | Variação dentro da coleção / orçamento | Reservar variações intencionais de formato, proximidade ou tratamento para temas diferentes. O diretor de arte relaciona variação à função editorial, não à aleatoriedade. | Cada variação corresponde a uma distinção de conteúdo; não há alternância decorativa que atrapalhe comparar itens equivalentes. |
| ART-008 | Presença humana / estratégia | Decidir quando pessoas ajudam a entender autoria, escala, uso ou atendimento. Definir tipo de cena, relação com a oferta e necessidade de contexto. | Cada pessoa mostrada possui função compreensível na narrativa; o projeto não usa uma face intercambiável para substituir informação ausente. |
| ART-009 | Materialidade percebida / sistema | Quando a tese pedir materialidade, especificar como superfície, luz, textura ou profundidade a expressam. Quando não pedir, manter o sistema adequado à leitura e ao conteúdo. | O material escolhido reforça a ideia central e continua legível em telas pequenas; sua remoção produziria uma perda expressiva explicável. |
| ART-010 | Textura informativa / variável | Escolher textura conforme origem e função: revelar material, época, processo ou suporte. Definir intensidade e regiões de aplicação com o especialista visual. | A textura não impede distinguir letras, contornos ou detalhes de produto; a função permanece identificável em tamanho real. |
| ART-011 | Geometria de recorte / família | Definir a relação entre forma do recorte e assunto: janela documental, objeto vazado, faixa panorâmica, sequência de detalhes ou outro formato. | O recorte preserva o ponto focal nos usos aprovados e acrescenta uma relação com o restante da composição. |
| ART-012 | Imagem como escala / decisão | Usar a mídia para criar intimidade, monumentalidade, contexto ou comparação. O diretor de arte estabelece a escala relativa do assunto diante de texto e viewport. | A percepção desejada aparece no protótipo; detalhes essenciais não desaparecem quando a imagem é reduzida para o celular. |
| ART-013 | Espaço negativo na mídia / máscara | Planejar áreas de repouso ou sobreposição dentro do próprio ativo. Definir essas áreas na produção em vez de depender de correções arbitrárias após o corte. | Texto e interface cabem nas áreas previstas em cada uso; rostos, mãos, produto e informação relevante não ficam cobertos. |
| ART-014 | Relação foto–ilustração / protocolo | Se ambos forem usados, definir funções complementares, como foto para realidade e ilustração para mecanismo. Escolher um elemento de continuidade entre linguagens. | A troca de linguagem corresponde a uma mudança de função e não faz uma demonstração parecer prova de execução real. |
| ART-015 | Direção de ícones / linguagem | Escolher o nível de abstração e a gramática visual dos ícones conforme tarefa e contexto. Ícones funcionais e desenhos expressivos podem ter sistemas distintos com papéis claros. | Ícones de mesma função possuem coerência; símbolos ambíguos recebem texto ou outra forma de identificação. |
| ART-016 | Uso de ornamentos / função | Atribuir ao ornamento uma função concreta: orientar, ligar conteúdos, marcar mudança, expressar tema ou construir ritmo. Sua quantidade depende da densidade informativa disponível. | Cada ornamento possui função registrável; elementos que apenas competem com conteúdo prioritário são removidos ou reposicionados. |
| ART-017 | Assinatura tipográfica expressiva / gesto | O diretor de arte, com tipografia, escolhe se existe um gesto excepcional: corte, mudança de escala, alinhamento, contraste de voz ou composição de palavras. Definir sua ocasião de uso. | O gesto pode ser reconhecido e lido nos contextos aprovados; ele não se espalha para todos os títulos automaticamente. |
| ART-018 | Contraste de linguagens / relação | Definir pares de expressão que gerem sentido, como precisão técnica junto de registro humano ou arquivo documental junto de estrutura espacial. A relação deve nascer do conteúdo. | Os dois lados cumprem funções diferentes e compreensíveis; retirar um deles modifica a narrativa, não apenas a decoração. |
| ART-019 | Intensidade da marca na mídia / escolha | Determinar quando cores, formas ou assinaturas da marca aparecem dentro de fotos e vídeos e quando o registro deve respirar sozinho. Depende da necessidade de reconhecimento e de evidência. | A presença da marca não obstrui o assunto; a coleção mantém identidade mesmo nos ativos sem aplicação literal do logotipo. |
| ART-020 | Imagem de abertura / critério | Selecionar a mídia inicial pela capacidade de apresentar a unidade de valor, abrir uma pergunta útil ou demonstrar a tese. O diretor de arte compara possibilidades com conteúdo real. | A imagem de abertura tem uma justificativa específica para essa oferta e permanece eficaz sem uma legenda genérica de marketing. |
| ART-021 | Sequência visual / storyboard | Organizar mídias para mudar distância, informação ou perspectiva ao longo da página. A sequência pode aproximar, comparar, revelar processo ou ampliar contexto. | Duas mídias consecutivas não repetem a mesma informação por falta de planejamento; a progressão pode ser descrita com verbos. |
| ART-022 | Tratamento de ausência de mídia / alternativa | Quando um ativo não existir, escolher uma solução autoral coerente: diagrama exato, composição tipográfica, objeto produzido ou conteúdo editorial. Registrar a função que a alternativa preserva. | A alternativa responde à necessidade original e possui acabamento completo; um retângulo vazio não passa como solução final. |
| ART-023 | Coerência entre imagem estática e movimento / vínculo | Definir como um vídeo, sequência ou animação pertence à mesma direção de arte das imagens: enquadramento, escala, luz, ritmo ou estrutura. | O frame de entrada e o estado estático de fallback mantêm a composição e a identidade da seção. |
| ART-024 | Variação de direção por segmento / regra | Se produtos, públicos ou editorias pedirem identidades secundárias, definir o que muda e o que permanece. O diretor de criação controla o parentesco entre segmentos. | A pessoa reconhece o segmento sem perder a identidade do site; uma nova categoria pode ser adicionada seguindo a regra. |
| ART-025 | Prova de originalidade compositiva / revisão | Comparar as propostas internas pela organização de relações, não só por cor ou fonte. O diretor de arte verifica se a tese gerou disposição e mídia próprias. | Duas direções candidatas diferem em pelo menos uma decisão estrutural relevante, como fluxo de leitura, silhueta ou papel da imagem. |
| ART-026 | Critério de descarte visual / decisão | Antes de ampliar um recurso, definir em que condição ele deixa de servir: perda de leitura, irrelevância temática, custo desproporcional ou conflito com uso. | A equipe consegue rejeitar um recurso visualmente atraente quando ele falha no critério registrado, preservando a intenção por outra solução. |

### NAR · Arquitetura narrativa e relações entre dobras

| ID | Parâmetro/tipo | Regra de resolução/valor | Teste de aceitação |
|---|---|---|---|
| NAR-001 | Pergunta de entrada / frase | O estrategista define a pergunta que o visitante precisa responder primeiro conforme sua origem e conhecimento. A abertura pode explicar, mostrar ou situar, desde que resolva essa pergunta. | A primeira composição contém uma resposta identificável; a pessoa não precisa percorrer a página para descobrir sua categoria ou finalidade. |
| NAR-002 | Unidade narrativa por seção / objeto | Cada seção recebe uma ideia e uma função dominantes: apresentar, demonstrar, comparar, provar, explicar ou conduzir. Funções auxiliares são subordinadas. | É possível resumir a contribuição exclusiva da seção em uma frase; se duas seções têm a mesma contribuição, a distinção é justificada ou consolidada. |
| NAR-003 | Sequência de perguntas / grafo | Ordenar as dúvidas pela dependência entre respostas. Permitir caminhos alternativos quando públicos ou tarefas pedirem ordens diferentes. | Nenhuma conclusão depende exclusivamente de uma informação apresentada depois; caminhos alternativos têm entradas e retornos claros. |
| NAR-004 | Promessa e demonstração / vínculo | Vincular cada promessa relevante a uma explicação, demonstração ou evidência apropriada. O estrategista decide a proximidade conforme a dificuldade de acreditar e entender. | A pessoa encontra o suporte da promessa sem procurar em uma seção sem relação; o suporte explica aquela afirmação específica. |
| NAR-005 | Abertura de curiosidade / lacuna controlada | Quando a narrativa usar revelação, definir qual informação pode esperar e qual deve aparecer imediatamente para orientar. | A lacuna cria uma pergunta pertinente, mas não esconde o tipo de oferta, o conteúdo essencial de uma ação ou uma condição necessária à decisão. |
| NAR-006 | Papel do primeiro deslocamento / transição | Planejar o que a primeira rolagem acrescenta: contexto, prova, produto em uso, seleção ou aprofundamento. O compositor traduz essa mudança em continuidade visual. | A segunda região não repete apenas a headline inicial; ela produz um avanço de informação nomeado no plano narrativo. |
| NAR-007 | Ligação entre dobras / relação | Para cada par de seções, escolher uma relação: pergunta–resposta, geral–detalhe, antes–depois, tese–evidência, alternativa–critério ou continuidade editorial. | A passagem pode ser explicada por uma relação concreta; conectores e mudanças visuais apoiam essa relação. |
| NAR-008 | Ritmo de informação / curva | Distribuir trechos de alta concentração e de síntese conforme a complexidade do conteúdo. O estrategista define o esforço; o compositor resolve o espaço. | O mapa mostra onde o visitante precisa ler, observar, comparar e agir; todas as seções não exigem o mesmo tipo de atenção. |
| NAR-009 | Camada de leitura rápida / roteiro | Selecionar o conteúdo que precisa funcionar durante uma varredura: títulos, legendas, números contextualizados e ações. A seleção deve contar uma história suficiente. | Ler apenas essa camada permite identificar a oferta, a diferença relevante e o próximo passo, sem depender de frases decorativas. |
| NAR-010 | Camada de aprofundamento / arquitetura | Disponibilizar detalhes conforme a necessidade: texto contínuo, páginas internas, expansões, filtros ou documentos. O formato depende do esforço de comparação e da frequência de uso. | Quem precisa de detalhe encontra uma rota explícita; o aprofundamento mantém contexto e não obriga todos os visitantes a consumir o mesmo volume. |
| NAR-011 | Localização de objeções / mapa | Relacionar dúvidas concretas ao ponto em que surgem: abrangência junto de serviço, compatibilidade junto de produto, condições junto da oferta. | As respostas essenciais aparecem no momento da decisão correspondente; uma FAQ final não é a única fonte de informação crítica. |
| NAR-012 | Progressão de prova / sequência | Ordenar evidências segundo sua capacidade de sustentar o que já foi apresentado: amostra, processo, caso, dado, avaliação ou demonstração. Usar apenas materiais disponíveis e pertinentes. | Cada evidência sustenta uma alegação identificável e acrescenta informação; a sequência não é uma coleção de selos sem relação com a narrativa. |
| NAR-013 | Profundidade de caso / estrutura | Para trabalhos e resultados, decidir o nível necessário de contexto, intervenção, execução e consequência. A profundidade depende da decisão que o caso deve ajudar a tomar. | O caso permite entender o que foi feito e em que circunstância; sua imagem não precisa carregar sozinha todo o argumento. |
| NAR-014 | Comparação de alternativas / enquadramento | Definir os critérios pelos quais opções podem ser comparadas: uso, escopo, esforço, compatibilidade, preço ou outro atributo pertinente. | As alternativas usam critérios equivalentes; o design não disfarça ausência de informação de uma opção com destaque visual de outra. |
| NAR-015 | Apresentação de processo / recorte | Escolher as etapas do processo que mudam entendimento, confiança ou preparação do visitante. A narrativa pode agrupar operações internas sem valor para o público. | Cada etapa apresentada responde ao que acontece, ao que o visitante faz ou ao que recebe; rótulos internos sem utilidade ficam fora do site. |
| NAR-016 | Narrativa de produto / rota | Decidir se o produto é compreendido melhor por uso, partes, contexto, tarefa, transformação ou coleção. Vincular a escolha à pergunta de entrada. | As seções seguem a rota escolhida com exemplos concretos; a apresentação não deriva automaticamente de uma lista genérica de benefícios. |
| NAR-017 | Narrativa de serviço / rota | Escolher como tornar tangível o serviço: escopo, entregas, pessoas, decisões, método ou exemplos de execução. A escolha depende do que o público precisa avaliar. | A pessoa consegue dizer o que será realizado e como avaliar adequação; abstrações sobre excelência não ocupam o lugar dessas informações. |
| NAR-018 | Momento do CTA / condição | Posicionar a ação quando o visitante já recebeu a informação necessária ou quando um segmento está pronto mais cedo. Definir essa condição para cada ocorrência. | Cada CTA tem justificativa narrativa; repetições correspondem a pontos reais de decisão e levam a um destino coerente. |
| NAR-019 | Continuidade após o CTA / promessa | Definir o que a pessoa espera que aconteça após cada ação: abrir trabalho, escolher horário, receber proposta, iniciar compra ou outra tarefa específica. | Texto, destino e primeira tela do próximo passo correspondem à mesma promessa; não ocorre mudança inesperada de tarefa. |
| NAR-020 | Segmentação narrativa / regras | Se públicos têm perguntas diferentes, escolher seleção explícita, navegação por necessidade ou percursos internos. Evitar exigir segmentação quando o conteúdo comum resolve a tarefa. | Cada caminho oferece conteúdo específico e permite retornar; as diferenças não são apenas troca de nome em seções idênticas. |
| NAR-021 | Cadência de repetição / função | Repetir apenas aquilo que precisa ser lembrado em novos contextos, como condição, argumento central ou ação. Definir o que cada repetição acrescenta. | Cada repetição traz contexto, prova ou oportunidade de ação; blocos consecutivos não reformulam a mesma ideia sem avanço. |
| NAR-022 | Final da página / resolução | Decidir o estado em que a leitura deve terminar: preparado para agir, orientado para explorar ou com resposta completa. O fechamento resolve a promessa narrativa correspondente. | O último bloco útil oferece uma conclusão ou um próximo passo pertinente; o rodapé não precisa compensar uma narrativa interrompida. |
| NAR-023 | Independência de entrada / requisito | Considerar entradas por links internos, busca e compartilhamento. Dar contexto suficiente às páginas e seções que podem ser acessadas diretamente. | A página interna comunica assunto, relação com o site e ação possível sem exigir leitura prévia da home. |
| NAR-024 | Relação entre páginas / arquitetura | Definir o papel de cada página na jornada e a informação que ela recebe ou entrega. O estrategista evita repetir a home inteira em cada destino. | Um mapa de navegação mostra a contribuição de cada página; links para aprofundamento entregam conteúdo que não estava disponível antes. |
| NAR-025 | Fechamento de lacunas / auditoria | Revisar perguntas abertas ao longo da narrativa e classificar quais são resolvidas na página, em outro destino ou em contato. Informar a rota adequada quando necessário. | Nenhuma pergunta essencial à ação fica sem resposta ou caminho; a equipe consegue listar o destino de cada lacuna deliberada. |
| NAR-026 | Ensaio de percurso / simulação explícita | Percorrer a narrativa usando os cenários registrados, sem tratar a simulação interna como pesquisa com pessoas reais. Anotar onde o cenário exige informação ausente. | O relatório distingue observação do protótipo, inferência da equipe e resultado de teste real; as lacunas concretas geram alterações rastreáveis. |

### COM · Composição, layout autoral e escala espacial

| ID | Parâmetro/tipo | Regra de resolução/valor | Teste de aceitação |
|---|---|---|---|
| COM-001 | Silhueta do hero / escolha estrutural | O compositor escolhe uma silhueta compatível com a tese: campo editorial, objeto dominante, palco de mídia, composição assimétrica, índice navegável, sequência ou outra solução própria. | Ao reduzir a primeira tela a massas sem texto, a organização é intencional e difere de uma distribuição automática de título, parágrafo e botão. |
| COM-002 | Centro de atenção / mapa | Definir qual elemento deve ser percebido primeiro, segundo e terceiro por estado. Usar escala, posição, contraste e espaço conforme o conteúdo, sem depender só de tamanho. | A captura possui um elemento dominante e uma sequência de atenção justificável; mídia, palavra e ação não competem involuntariamente pelo mesmo lugar. |
| COM-003 | Hierarquia visual versus semântica / relação | Manter a semântica dos títulos correta enquanto a hierarquia visual segue a tese. O H1 pode ser contextual e uma imagem, palavra de marca ou demonstração ocupar maior massa visual. | A página possui identificação semântica coerente e assunto compreensível; destaque visual não obriga converter todo elemento grande em H1. |
| COM-004 | Massa do wordmark / razão | Definir o peso espacial da marca em relação ao conteúdo: assinatura discreta, âncora de navegação, palavra editorial ou protagonista. O diretor de criação decide pelo papel da marca na experiência. | O wordmark ocupa espaço compatível com sua função, não bloqueia a tarefa e mantém legibilidade nas escalas aprovadas. |
| COM-005 | Sistema de alinhamento / gramática | Escolher eixos e relações de alinhamento que organizem conteúdo diferente. O compositor pode usar grade regular, eixos deslocados ou composição editorial, conforme a tese. | Elementos relacionados compartilham eixos reconhecíveis; desvios têm função e não surgem de margens improvisadas em cada componente. |
| COM-006 | Regra de largura / função | Definir larguras segundo tarefa: leitura, comparação, galeria, dados ou palco visual. Container único é uma opção, não uma obrigação para todos os conteúdos. | Cada largura permite executar a tarefa correspondente; mudanças entre regiões são deliberadas e mantêm orientação. |
| COM-007 | Proporção entre massas / relação | Estabelecer a relação entre texto, mídia e espaço disponível por seção. As proporções nascem da prioridade narrativa e da natureza do ativo. | O conteúdo prioritário recebe área suficiente; aumentar texto ou trocar imagem dentro dos casos previstos não destrói a composição. |
| COM-008 | Espaço de concentração / região | Reservar áreas em que informação ou imagem possa ser observada sem elementos concorrentes. Determinar sua extensão pela tarefa e pelo grau de detalhe necessário. | A região de concentração contém o assunto relevante e não acumula elementos acessórios por conveniência do componente. |
| COM-009 | Espaço de ligação / intervalo | Definir distâncias que indiquem pertencimento e separação entre título, mídia, legenda, ação e bloco seguinte. O sistema depende da densidade e da escala do projeto. | Itens relacionados parecem um grupo; a distância entre grupos não é confundida com a distância interna deles. |
| COM-010 | Densidade por região / perfil | Escolher regiões de consulta densa, leitura moderada ou exploração espaçada. O compositor relaciona densidade a frequência de uso, quantidade de dados e intenção narrativa. | A densidade muda quando a tarefa muda; um catálogo comparativo não recebe o mesmo tratamento de um manifesto visual por padrão. |
| COM-011 | Altura de seção / consequência | Deixar a altura resultar do conteúdo, da tarefa e do enquadramento desejado. Usar altura de viewport apenas quando houver intenção de palco ou experiência correspondente. | A seção não produz vazio desnecessário nem corte de conteúdo nas larguras aprovadas; a relação com a dobra possui justificativa. |
| COM-012 | Continuidade além da dobra / pista | Decidir quando expor parte do próximo conteúdo para sugerir continuidade. Escolher pista por recorte, sequência, índice ou gesto espacial coerente com o projeto. | A pista não parece um erro de corte e não esconde controles essenciais; a pessoa consegue descobrir a continuação. |
| COM-013 | Forma de transição entre seções / escolha | Usar continuidade, corte, sobreposição, inversão de densidade ou mudança de escala conforme a relação narrativa entre blocos. | A transição reforça a relação definida em NAR-007; mudanças visuais não ocorrem sem relação com conteúdo ou ritmo. |
| COM-014 | Repetição modular / limite | Escolher quais conteúdos merecem estrutura repetida para facilitar comparação e quais exigem composição específica. Definir os campos que mantêm o módulo coerente. | Itens equivalentes são comparáveis; seções diferentes não são forçadas ao mesmo card apenas para reutilizar código. |
| COM-015 | Exceção compositiva / regra | Reservar exceções para conteúdo de maior importância, mudança narrativa ou função diferente. Registrar o motivo e a extensão da exceção. | A exceção é percebida e tem significado; o sistema continua compreensível quando uma nova peça comum é adicionada. |
| COM-016 | Formato de coleção / seleção | Escolher lista, grade, trilha, sequência editorial, mapa ou outro formato pela tarefa de procurar, comparar ou explorar. | A coleção permite realizar a tarefa com os campos necessários visíveis; o formato não exige interação adicional sem benefício identificável. |
| COM-017 | Relação mídia–legenda / vínculo | Posicionar e dimensionar legenda conforme sua função: identificar, explicar, contextualizar ou orientar interação. | A legenda permanece associada à mídia correta em todas as composições; contexto indispensável não fica invisível em hover exclusivo. |
| COM-018 | Profundidade e planos / modelo | Quando houver camadas, definir plano de conteúdo, plano de interface e elementos sobrepostos, com função e ordem. A profundidade pode expressar relação ou foco. | Sobreposições preservam leitura e clique; nenhum elemento fica preso atrás de outro por ausência de modelo de planos. |
| COM-019 | Assimetria controlada / equilíbrio | Usar assimetria quando ela cria direção, contraste ou hierarquia. Compensar massas por posição, escala, detalhe e espaço, sem exigir espelhamento. | A composição tem caminho de leitura claro; o lado visualmente leve não contém conteúdo que deveria disputar prioridade. |
| COM-020 | Interrupção de ritmo / evento | Planejar uma mudança significativa de formato ou escala quando a narrativa pede reorientação. A interrupção deve anunciar conteúdo diferente ou renovar atenção para algo necessário. | Existe uma razão editorial para o evento; o recurso não se repete em toda seção até perder sua função. |
| COM-021 | Relação navegação–conteúdo / espaço | Definir quanto espaço e presença a navegação merece conforme profundidade do site e frequência de deslocamento. O sistema pode ser persistente, contextual ou editorial. | O conteúdo mantém área útil e a navegação pode ser encontrada nos momentos necessários; a escolha é verificada nos percursos prioritários. |
| COM-022 | Composição em largura estreita / nova relação | Reorganizar prioridades e relações para telas estreitas. O compositor escolhe o que muda de posição, proporção, sequência e formato, preservando intenção e função. | O resultado estreito constitui uma composição completa; não depende apenas de empilhar todos os blocos na ordem técnica do desktop. |
| COM-023 | Continuidade de assinatura entre larguras / vínculo | Preservar a característica reconhecível da direção de arte por meios adequados a cada largura. Uma assinatura de escala pode virar recorte ou relação de alinhamento. | A intenção visual é reconhecível nas versões amplas e estreitas sem exigir que tenham coordenadas ou proporções idênticas. |
| COM-024 | Composição para conteúdo variável / envelope | Definir casos curtos, típicos e extensos de texto, quantidade de itens e proporções de mídia. O integrador e o compositor escolhem respostas que preservem hierarquia. | Os três casos previstos mantêm leitura, agrupamento e ação; o layout não depende exclusivamente da frase usada na primeira maquete. |
| COM-025 | Enquadramento de estados / conjunto | Compor estados de espera, seleção, expansão, ausência e conclusão quando fizerem parte da tarefa. Dar a cada estado espaço e hierarquia adequados. | Os estados necessários parecem partes do mesmo produto e contêm informação útil; não são caixas improvisadas após o layout principal. |
| COM-026 | Verificação por miniatura e escala real / método | Revisar a página como miniatura para massas e ritmo, depois em escala real para leitura e operação. O compositor registra problemas diferentes encontrados em cada escala. | A miniatura revela hierarquia e variação; a escala real confirma que letras, controles e detalhes sustentam a composição prometida. |

### ORQ · Decisão compartilhada e coordenação entre agentes

| ID | Parâmetro/tipo | Regra de resolução/valor | Teste de aceitação |
|---|---|---|---|
| ORQ-001 | Contrato criativo único / registro versionado | O orquestrador mantém propósito, tese, público, decisões de expressão, dependências e critérios em um registro compartilhado. Especialistas recebem a mesma versão. | Cada entrega identifica a versão consumida; decisões incompatíveis não são integradas silenciosamente. |
| ORQ-002 | Autoridade por domínio / mapa | Nomear quem decide estratégia, direção de arte, conteúdo, composição e implementação. Agentes podem propor fora do domínio, mas a resolução pertence ao responsável indicado. | Cada conflito possui um decisor e um critério; dois agentes não sobrescrevem a mesma decisão sem revisão. |
| ORQ-003 | Ordem das decisões / grafo | Organizar dependências: tarefa e matéria-prima orientam tese; tese orienta composição e mídia; decisões estruturais orientam detalhes. Permitir ciclos explícitos de revisão. | Um especialista não recebe como fixa uma decisão ainda dependente de trabalho pendente sem indicação de hipótese. |
| ORQ-004 | Paralelismo seguro / distribuição | Paralelizar investigação e propostas independentes; sincronizar decisões que alteram os mesmos componentes ou relações. O orquestrador decide pontos de encontro. | Agentes trabalham simultaneamente sem produzir versões incompatíveis de uma mesma região; interfaces entre entregas estão definidas. |
| ORQ-005 | Formato de proposta / estrutura | Exigir intenção, solução, dependências, custo, alternativa e teste. Uma sugestão de cor, fonte ou layout deve dizer o que resolve no projeto. | A proposta pode ser avaliada sem adivinhar o motivo; adjetivos isolados não constituem entrega de especialista. |
| ORQ-006 | Quantidade de alternativas / orçamento | Escolher o número de direções segundo incerteza e tempo. Projetos com tese clara podem testar uma direção com variantes locais; alta incerteza pede conceitos estruturalmente distintos. | As alternativas exploram uma dúvida real; o processo não gera versões quase idênticas apenas para atingir uma quantidade. |
| ORQ-007 | Divergência produtiva / protocolo | Registrar desacordo em termos de objetivos e consequências: reconhecimento versus espaço, expressão versus consulta ou impacto versus manutenção. | A decisão final explicita qual objetivo ganhou prioridade e como o custo foi tratado; a divergência não termina em média arbitrária entre propostas. |
| ORQ-008 | Precedência de decisões / ordem | Aplicar instruções atuais do usuário, requisitos reais da tarefa, contrato validado e decisões locais nessa ordem. Uma regra genérica de estilo só participa quando ajuda o contexto. | O responsável consegue apontar a origem de uma decisão; preferências habituais do agente não anulam escolhas específicas do projeto. |
| ORQ-009 | Estado de certeza / etiqueta interna | Distinguir requisito, dado verificado, decisão criativa, hipótese e pendência. Decisões de gosto podem ser válidas quando identificadas como escolhas e justificadas pela tese. | A documentação não apresenta uma preferência como fato de mercado nem uma hipótese como resultado de teste. |
| ORQ-010 | Pedido de alteração / impacto | Toda mudança transversal informa quais relações afeta: fonte altera quebra e altura; mídia altera recorte e contraste; texto altera densidade e ritmo. | A mudança dispara revisão apenas das dependências relevantes; nenhuma alteração global é aplicada como ajuste isolado. |
| ORQ-011 | Responsabilidade de integração / proprietário | Designar um integrador para traduzir as entregas em um sistema coerente. O integrador pode resolver detalhes técnicos reversíveis, mantendo a intenção acordada. | Diferenças entre proposta e implementação são explicadas; simplificações com efeito visual retornam ao decisor responsável. |
| ORQ-012 | Liberdade local do agente / faixa | Definir quais escolhas o especialista resolve sozinho e quais afetam o sistema: seleção de ativo dentro do briefing, ajuste de recorte ou mudança de estrutura possuem alcances distintos. | O agente avança sem pedir validação para cada detalhe e registra decisões que mudam a tese, a narrativa ou componentes compartilhados. |
| ORQ-013 | Passagem de contexto / pacote | Transferir tarefa, intenção, decisões bloqueadas, exemplos representativos, estados e critérios de aceitação. Incluir somente materiais relevantes ao domínio. | O receptor consegue começar sem reconstruir a conversa inteira e sem inferir decisões que já foram tomadas. |
| ORQ-014 | Revisão transversal / pauta | Reunir especialistas nos pontos em que seus domínios se encontram: título e imagem, narrativa e sequência, cor e mídia, interação e composição. | A revisão produz decisões sobre relações concretas; não se reduz a uma rodada de elogios ou preferências pessoais. |
| ORQ-015 | Controle de homogeneização / inspeção | O orquestrador verifica se componentes reutilizados apagaram diferenças necessárias entre conteúdos. Solicitar composição específica quando a tarefa exigir outra estrutura. | A página possui variação vinculada a função; seções diferentes não compartilham o mesmo formato apenas por conveniência da biblioteca. |
| ORQ-016 | Critério de maturidade do conceito / portão | Expandir a direção quando propósito, tese, material principal e solução do trecho mais difícil estiverem claros. Incertezas reversíveis podem continuar registradas. | A equipe consegue explicar e demonstrar a direção com um protótipo representativo; a expansão não multiplica um problema estrutural ainda aberto. |
| ORQ-017 | Revisão com conteúdo realista / conjunto | Usar dados reais autorizados ou demonstrações identificadas com volume, variedade e formatos próximos ao uso previsto. | A composição foi vista com nomes, textos, imagens e quantidades representativos; placeholders vazios não sustentam aprovação. |
| ORQ-018 | Critério de conclusão / contrato | Definir conclusão por objetivos, estados e escopo: percurso principal executável, composição resolvida, conteúdo completo e divergências críticas tratadas. | A entrega atende ao contrato e declara limitações materiais; não termina apenas porque o código compilou ou uma tela parece agradável. |
| ORQ-019 | Orçamento de iteração / prioridade | Reservar esforço primeiro para problemas que alteram entendimento, estrutura ou tarefa; depois para refinamentos perceptivos. O diretor de criação pode priorizar um detalhe quando ele sustenta a assinatura. | Cada rodada tem uma pergunta a resolver; ajustes repetidos sem ganho identificável não prolongam o projeto. |
| ORQ-020 | Registro de descarte / memória de projeto | Guardar alternativas recusadas com motivo e condição que justificaria reconsiderá-las. Manter o registro curto e ligado à decisão. | Um agente novo não reintroduz uma ideia descartada sem nova evidência ou mudança de contexto. |
| ORQ-021 | Escalonamento de incerteza / regra | Resolver autonomamente escolhas reversíveis compatíveis com o contrato. Levar ao usuário apenas lacunas que mudem intenção, escopo ou compromisso e não possam ser resolvidas com contexto existente. | A equipe apresenta uma questão concreta com trabalho preparatório quando precisa de resposta; dúvidas rotineiras não interrompem a execução. |
| ORQ-022 | Separação entre documentação e produto / fronteira | Manter justificativas de agentes, nomes de parâmetros, diagnósticos e notas de implementação fora do conteúdo público. Transformar apenas o que ajuda o visitante em informação de interface. | O site não contém rótulos de trabalho como seção de prova social, hero premium, agente de copy ou notas técnicas sem função para o público. |
| ORQ-023 | Continuidade entre páginas / auditoria | Verificar se páginas diferentes compartilham a tese, o sistema de navegação e a linguagem, mantendo composições adequadas a seus conteúdos. | O projeto parece uma mesma organização e permite distinguir funções de páginas sem depender só do título. |
| ORQ-024 | Avaliação adversarial concreta / roteiro | Um revisor procura falhas específicas: informação essencial ausente, composição dependente de ativo impossível, ação sem destino, narrativa repetida ou assinatura sem implementação. | Cada achado informa elemento, consequência e correção possível; o revisor não substitui o trabalho por uma lista genérica de boas práticas. |
| ORQ-025 | Aprovação de exceção / justificativa | Permitir exceções ao sistema quando conteúdo ou tarefa as exigirem. O responsável define alcance, motivo e comportamento nos demais contextos. | A exceção resolve um caso identificável e não vira uma regra global acidental; futuras ocorrências semelhantes têm orientação. |
| ORQ-026 | Entrega de intenção preservada / dossiê curto | Ao concluir, registrar tese, decisões estruturais, componentes, requisitos de mídia e limites para evolução. O documento deve permitir manutenção sem congelar a criatividade. | Outra pessoa consegue adicionar uma página ou conteúdo coerente e sabe quais decisões pode reinterpretar sem perder a identidade do projeto. |

**Contagem deste módulo:** 130 parâmetros únicos, distribuídos em CON 26, ART 26, NAR 26, COM 26 e ORQ 26.


---

## SISTEMA VISUAL: TIPOGRAFIA, COR, SUPERFÍCIES E CONTROLES

Este bloco contém decisões de projeto. Cada valor deve ser resolvido para a marca, o conteúdo e a interface em construção. Faixas sugeridas são pontos de partida internos, não normas universais nem valores a copiar para todos os projetos. O resultado da resolução é um conjunto de tokens concretos e componentes renderizados.

### TIP — Engenharia tipográfica e desenho do texto

Responsável: agente de tipografia. Dependências: intenção da marca, conteúdo real, composição e idiomas. Entrega: famílias e arquivos existentes, pesos carregados, papéis tipográficos e regras por largura. A semântica HTML e o tamanho visual são decisões separadas.

| ID | Parâmetro / tipo | Regra de resolução / valor | Teste de aceitação |
| --- | --- | --- | --- |
| TIP-001 | `type.intent` / objeto | Traduzir o caráter desejado em características de letra: largura, contraste de traço, terminais, proporção e ritmo. Vincular cada escolha à marca ou à tarefa. | A descrição permite eliminar famílias incompatíveis sem recorrer a “bonita” ou “moderna”. |
| TIP-002 | `type.role_map` / mapa | Definir papéis display, título, subtítulo, corpo, legenda, interface, metadado e número apenas quando utilizados. | Todo texto visível aponta para um papel; papéis diferentes têm função identificável. |
| TIP-003 | `type.semantic_map` / mapa | Atribuir H1–H6 pela estrutura do conteúdo; atribuir escala visual por composição. Um H1 pode ser discreto ao lado de uma imagem ou marca dominante. | A hierarquia semântica continua coerente quando o CSS é removido. |
| TIP-004 | `type.family_budget` / inteiro | Resolver o número de famílias por função. Começar a avaliação com uma ou duas; adicionar outra somente para uma função demonstrável. | Cada família adicional resolve uma diferença que não é resolvida por peso, tamanho ou estilo. |
| TIP-005 | `type.candidate_set` / lista | Comparar um pequeno conjunto de famílias com as mesmas frases reais, números e caracteres do projeto. | A escolha registra a frase utilizada e uma diferença visual relevante entre candidatas. |
| TIP-006 | `type.asset_manifest` / lista | Registrar família, arquivo ou URL resolvida, formato, origem, pesos e estilos disponíveis para uso. | Cada referência de fonte existe e pode ser carregada no ambiente da implementação. |
| TIP-007 | `type.primary_family` / string | Escolher a família dominante pelo desenho das letras e pelo conteúdo mais frequente. | Parágrafos, títulos e controles de amostra foram renderizados com a família. |
| TIP-008 | `type.secondary_family` / string ou nulo | Definir a função exata da família auxiliar: metadados, títulos editoriais, código ou contraste de voz. | A família secundária não aparece em elementos fora do papel declarado sem uma variante explícita. |
| TIP-009 | `type.fallback_stack` / lista | Escolher fallback compatível em largura e proporção; prever ausência temporária ou definitiva da fonte principal. | A página permanece legível e utilizável com o arquivo principal bloqueado no ambiente de teste. |
| TIP-010 | `type.glyph_coverage` / conjunto | Conferir acentos, moeda, símbolos, sinais matemáticos e alfabetos dos idiomas do produto. | As strings de teste não apresentam caracteres ausentes nem mistura involuntária de famílias. |
| TIP-011 | `type.weight_map` / mapa numérico | Mapear pesos reais para papéis e estados. Evitar declarar pesos que o arquivo não fornece quando isso produz síntese indesejada. | Os pesos solicitados correspondem aos arquivos ou ao intervalo da fonte variável. |
| TIP-012 | `type.variable_axes` / mapa | Se a fonte for variável, registrar apenas eixos suportados e os valores usados, como peso, largura e tamanho óptico. | Alterar o eixo produz o efeito previsto sem depender de eixos inexistentes. |
| TIP-013 | `type.optical_size` / número ou automático | Aplicar tamanho óptico somente quando suportado; avaliar títulos extremos e corpo pequeno separadamente. | As duas escalas permanecem legíveis e não apresentam espessura inadequada à função. |
| TIP-014 | `type.base_size` / rem | Resolver o corpo principal pelo tipo de leitura, densidade e distância esperada. Faixa inicial de estudo: 1–1,25 rem; interfaces densas exigem decisão própria. | Texto real é legível no celular, no desktop e com ampliação, sem reduzir fonte para esconder excesso de conteúdo. |
| TIP-015 | `type.scale_model` / enum | Escolher escala modular, escala óptica manual ou híbrida. Registrar os tamanhos finais por papel. | O conjunto apresenta hierarquia consistente sem exigir que todos os tamanhos sigam uma razão matemática. |
| TIP-016 | `type.display_size` / função | Dimensionar texto de impacto pela largura útil, extensão e papel na composição. Fixar mínimo e máximo quando houver escala fluida. | O texto não invade o CTA, o corte da imagem ou a borda da tela nas larguras previstas. |
| TIP-017 | `type.heading_sizes` / mapa | Definir tamanhos de títulos por nível visual, incluindo títulos de seção e de componente. | Duas funções equivalentes usam o mesmo papel ou uma variante justificada. |
| TIP-018 | `type.body_variants` / mapa | Definir corpo de leitura, texto de interface e texto auxiliar conforme extensão e proximidade da ação. | Textos auxiliares permanecem legíveis e não competem com a informação principal. |
| TIP-019 | `type.fluid_formula` / expressão CSS | Quando necessário, calcular interpolação entre larguras e tamanhos definidos; usar limites explícitos em `clamp()` ou equivalente. | Os valores mínimos, intermediários e máximos foram medidos; ampliação de texto continua possível. |
| TIP-020 | `type.line_height` / mapa sem unidade | Resolver entrelinha por família, escala e extensão. Avaliar títulos compactos e parágrafos separadamente. | Ascendentes e descendentes não se sobrepõem; blocos longos mantêm leitura confortável. |
| TIP-021 | `type.letter_spacing` / mapa em em | Definir tracking por papel e tamanho. Avaliar caixa alta, títulos grandes e pequenos metadados como casos distintos. | A densidade corresponde à direção escolhida sem colar letras ou afastar palavras indevidamente. |
| TIP-022 | `type.word_spacing` / mapa | Alterar espaço entre palavras apenas quando a família ou a composição exigir. | A separação entre palavras continua clara em todas as larguras previstas. |
| TIP-023 | `type.text_measure` / ch ou largura | Definir largura de leitura por função; estudar aproximadamente 45–75 caracteres para prosa contínua como hipótese de composição, não regra rígida. | O parágrafo real foi revisado visualmente; o tamanho não é adotado só por estar na faixa sugerida. |
| TIP-024 | `type.heading_line_targets` / mapa | Registrar a intenção de linhas para títulos críticos em larguras de controle, considerando o conteúdo final. | O título renderizado possui a silhueta aprovada; a solução não depende de uma quebra inadequada em outras larguras. |
| TIP-025 | `type.line_break_strategy` / enum | Escolher fluxo natural, balanceamento, quebra editorial por largura ou combinação. Preferir quebras que preservem unidades de sentido. | Não há linha isolada com palavra irrelevante nem quebra fixa que destrua o celular. |
| TIP-026 | `type.emphasis` / conjunto | Definir meios de ênfase permitidos por função: peso, cor, itálico, sublinhado ou destaque de fundo. | A ênfase identifica a informação escolhida e não transforma todo o parágrafo em destaque. |
| TIP-027 | `type.case_policy` / mapa | Resolver caixa alta, sentença ou título por papel e idioma. | Rótulos extensos continuam compreensíveis; nomes próprios e siglas preservam grafia correta. |
| TIP-028 | `type.alignment` / mapa | Definir alinhamento por bloco, eixo de composição e direção de leitura. | Elementos relacionados compartilham âncora visual; centralização não é aplicada automaticamente a toda seção. |
| TIP-029 | `type.paragraph_rhythm` / tokens | Separar espaço entre parágrafos, título e texto, texto e lista, lista e ação. | A proximidade comunica agrupamento antes da leitura do conteúdo. |
| TIP-030 | `type.numeric_features` / mapa | Selecionar números tabulares para colunas e valores que mudam; números proporcionais para texto editorial quando adequado. | Atualizações de preço, relógio ou tabela não provocam desalinhamento evitável. |
| TIP-031 | `type.currency_units` / mapa | Definir tamanho, posição, baseline e espaçamento de moeda, unidade e periodicidade. | O visitante identifica valor total, unidade e condição sem interpretar notação ambígua. |
| TIP-032 | `type.punctuation` / regras | Definir aspas, sinais, travessões quando permitidos pelo usuário, separadores e alinhamento óptico. | A pontuação é consistente no idioma; preferência explícita do usuário é aplicada. |
| TIP-033 | `type.link_treatment` / estados | Definir aparência de link dentro de texto e de ação isolada, incluindo foco e visita quando relevante. | Um link textual pode ser identificado sem depender apenas de uma mudança sutil de cor. |
| TIP-034 | `type.overflow_policy` / mapa | Definir quebra, expansão ou truncamento por tipo de texto. Truncar apenas onde o conteúdo completo permanece acessível. | Nome longo, URL, número e título extensos não rompem a caixa. |
| TIP-035 | `type.locale_expansion` / amostras | Usar conteúdo real de cada idioma ou amostras plausíveis de maior extensão; prever direções de escrita necessárias. | Botões, menu e títulos comportam as traduções previstas sem redução indiscriminada de fonte. |
| TIP-036 | `type.wordmark_mode` / enum | Escolher marca como texto, SVG ou imagem conforme o desenho da identidade; manter alternativa textual acessível. | A marca tem arquivo ou construção real, nitidez adequada e proporção própria. |
| TIP-037 | `type.text_on_media` / contrato | Reservar zona de contraste e zona de assunto na mídia; especificar overlay ou suporte quando necessário. | O texto continua legível nos enquadramentos e estados de vídeo efetivamente usados. |
| TIP-038 | `type.font_loading` / estratégia | Selecionar carregamento e fallback conforme prioridade de leitura, peso dos arquivos e risco de mudança de layout. | O primeiro conteúdo útil aparece e a troca de fonte não provoca uma composição quebrada. |
| TIP-039 | `type.metric_adjustment` / objeto | Quando necessário, ajustar métricas do fallback com recursos suportados e valores medidos. | A melhoria é verificada em renderização com e sem a fonte principal. |
| TIP-040 | `type.component_inheritance` / regras | Garantir que inputs, botões, tabelas e elementos nativos recebam os papéis tipográficos definidos. | Não há fonte padrão do navegador surgindo apenas em controles. |
| TIP-041 | `type.sample_sheet` / artefato | Renderizar palavras da marca, título longo, texto curto, parágrafo, números, moeda e controles com os tokens escolhidos. | A folha permite verificar hierarquia e caracteres antes de espalhar o sistema pela página. |
| TIP-042 | `type.change_impact` / dependências | Toda mudança de família, peso, tamanho ou texto crítico invalida as verificações de quebra, altura e alinhamento dependentes. | As regiões afetadas são recapturadas; reduzir tamanho não mascara uma fonte que falhou ao carregar. |

### COR — Paleta por função, contraste e distribuição

Responsável: agente de cor. Dependências: marca, mídia, composição e estados de interface. Entrega: tokens semânticos, valores concretos, pares de contraste e distribuição por seção. Cor de marca e cor de estado não são automaticamente intercambiáveis.

| ID | Parâmetro / tipo | Regra de resolução / valor | Teste de aceitação |
| --- | --- | --- | --- |
| COR-001 | `color.input_constraints` / objeto | Registrar cores fornecidas, associações obrigatórias, cores vetadas e liberdade de variação. | Nenhum token escolhido contradiz uma preferência explícita aplicável ao projeto. |
| COR-002 | `color.intended_relations` / objeto | Definir relações concretas: fundo quente com texto frio, contraste neutro, proximidade tonal ou oposição cromática. | As relações podem ser apontadas nos valores e nos blocos renderizados. |
| COR-003 | `color.role_inventory` / mapa | Criar papéis de fundo, superfície, texto, borda, ação, foco e estado antes de definir valores finais. | Cores utilizadas em componentes possuem função registrada. |
| COR-004 | `color.palette_budget` / objeto | Resolver quantas cores de identidade, neutros e estados são necessárias; não contar tons derivados como novas marcas. | A variedade cromática acompanha funções reais e não uma quantidade arbitrária de enfeites. |
| COR-005 | `color.base_background` / cor | Definir o fundo predominante pela direção visual e pelas mídias principais. | O fundo foi avaliado com texto, imagem e componente real. |
| COR-006 | `color.surface_levels` / mapa | Definir níveis de superfície suficientes para separar conteúdo, agrupamento e sobreposição. | Os níveis permanecem distinguíveis sem exigir borda e sombra em todas as caixas. |
| COR-007 | `color.primary_text` / cor | Resolver a cor de leitura principal no fundo predominante. | O par atende ao critério de contraste aplicável e à intenção de leitura. |
| COR-008 | `color.secondary_text` / cor | Criar hierarquia para metadados sem reduzir sua legibilidade abaixo do necessário. | O texto secundário continua legível no menor tamanho de uso. |
| COR-009 | `color.inverse_pairs` / mapa | Definir pares completos para seções escuras ou claras invertidas: texto, bordas, ações e estados. | Uma seção invertida não herda links ou ícones invisíveis do tema anterior. |
| COR-010 | `color.action_accent` / cor | Escolher o destaque de ação considerando a identidade e a competição visual da página. | O CTA principal se destaca no contexto real, inclusive próximo às imagens. |
| COR-011 | `color.secondary_action` / conjunto | Definir aparência de ação secundária por diferença de preenchimento, borda ou texto. | A prioridade entre ações pode ser reconhecida sem ler as duas. |
| COR-012 | `color.decorative_accent` / cor ou nulo | Separar o acento decorativo do acento de ação quando a mídia ou a identidade exigir. | Um elemento decorativo não parece clicável por usar tratamento idêntico ao botão principal. |
| COR-013 | `color.hue_relations` / mapa | Resolver matizes de apoio por relação explícita com o principal ou com o material fotografado. | A escolha possui vínculo identificável com a direção e não resulta de seleção aleatória. |
| COR-014 | `color.lightness_steps` / lista | Definir passos tonais para superfícies, estados e divisórias; evitar diferenças que só existam no código. | Os passos usados para distinguir informação são perceptíveis na renderização final. |
| COR-015 | `color.chroma_hierarchy` / mapa | Concentrar ou distribuir saturação segundo a prioridade visual; registrar quais elementos podem ser mais intensos. | O foco principal não disputa saturação máxima com todos os componentes. |
| COR-016 | `color.neutral_temperature` / enum ou objeto | Resolver neutros frios, quentes ou neutros a partir da identidade e da fotografia. | Fundos, superfícies e bordas pertencem à mesma lógica de temperatura, salvo contraste intencional. |
| COR-017 | `color.area_allocation` / mapa por seção | Estimar a participação de fundo, mídia e acentos; usar como ferramenta de composição, sem impor proporção universal. | A captura mostra a distribuição planejada e explica eventuais mudanças. |
| COR-018 | `color.section_sequence` / lista | Definir a sequência cromática da página em conjunto com a narrativa. | Alternância clara/escura corresponde a mudança de assunto, ênfase ou ritmo. |
| COR-019 | `color.section_transition` / enum | Escolher corte direto, borda, continuidade de fundo ou transição visual coerente. | A transição não cria faixa vazia acidental nem mistura componentes sem separação. |
| COR-020 | `color.alpha_policy` / mapa | Resolver transparência com o fundo efetivo; registrar composição RGBA quando usada. | A cor resultante foi avaliada sobre os fundos reais em que aparece. |
| COR-021 | `color.gradient_spec` / objeto ou nulo | Se a direção admitir gradiente, definir tipo, posições, paradas, ângulo e função. Caso contrário, usar superfícies sólidas. | O gradiente tem função específica e respeita preferências explícitas de cor. |
| COR-022 | `color.media_overlay` / objeto | Resolver overlay para leitura, integração cromática ou recorte de foco; especificar intensidade e região. | Detalhes úteis da mídia permanecem visíveis e o contraste do texto é verificado. |
| COR-023 | `color.hover_state` / mapa | Definir a mudança de cor por tipo de controle; considerar estado inverso e componentes sobre imagem. | O estado responde à interação e não apaga ícone ou rótulo. |
| COR-024 | `color.active_state` / mapa | Definir cor de aba selecionada, item ativo, pressionamento e rota atual. | Estado selecionado é distinguível de hover e não depende exclusivamente da cor. |
| COR-025 | `color.focus_state` / objeto | Definir indicação visível de foco com contraste adequado aos fundos possíveis. | Navegação por teclado mostra claramente o elemento ativo. |
| COR-026 | `color.disabled_state` / objeto | Resolver aparência de indisponibilidade junto de semântica e motivo quando necessário. | A indisponibilidade não é confundida com erro de carregamento ou controle normal. |
| COR-027 | `color.success_state` / objeto | Definir cor, ícone e texto de confirmação de acordo com o sistema. | A confirmação continua compreensível sem percepção da cor. |
| COR-028 | `color.error_state` / objeto | Definir erro de campo, erro global e falha temporária sem misturar seus significados. | Mensagem e contexto identificam o problema e a ação possível. |
| COR-029 | `color.warning_info` / mapa | Diferenciar aviso e informação apenas quando esses estados existirem no produto. | O tratamento comunica urgência relativa sem criar alarmes desnecessários. |
| COR-030 | `color.link_pairs` / mapa | Definir links em corpo, footer, superfícies invertidas e fundos de mídia. | Cada combinação prevista permanece legível e identificável como link. |
| COR-031 | `color.text_contrast` / relatório | Para a meta WCAG AA, verificar 4,5:1 em texto normal e 3:1 no texto classificado como grande; aplicar as definições e exceções do critério [F1]. | Os pares reais, tamanhos e pesos usados foram verificados; não há arredondamento que transforme falha em aprovação. |
| COR-032 | `color.text_on_video` / conjunto de frames | Verificar o contraste nos estados claros e escuros relevantes do vídeo; preferir suporte estável para texto essencial. | A legibilidade não depende de um único frame favorável. |
| COR-033 | `color.color_independent_meaning` / mapa | Associar cor a texto, forma, ícone ou posição sempre que transmitir estado ou classificação. | A informação necessária continua compreensível em visualização sem cor. |
| COR-034 | `color.data_palette` / lista condicional | Para gráficos, escolher escala categórica, sequencial ou divergente conforme a natureza dos dados. | Séries, ordem e centro da escala correspondem ao significado dos valores. |
| COR-035 | `color.media_harmony` / registro | Avaliar a paleta com a imagem final, não com um retângulo substituto. | A troca de imagem dispara revisão de acentos, overlays e contraste dependentes. |
| COR-036 | `color.theme_mapping` / mapa condicional | Criar variações de tema somente quando previstas; mapear papéis semânticos, não inverter valores mecanicamente. | Cada tema mantém contraste, mídia adequada e hierarquia. |
| COR-037 | `color.display_support` / objeto | Se usar espaços de cor avançados, definir fallback compatível e verificar a aparência no suporte esperado. | Nenhum componente essencial depende de um valor ignorado pelo navegador alvo. |
| COR-038 | `color.token_naming` / mapa | Nomear por função, por exemplo `text-primary` e `surface-raised`, mantendo as cores base separadas. | Trocar um papel não exige procurar valores hexadecimais dispersos. |
| COR-039 | `color.override_registry` / lista | Registrar exceções locais por elemento, intenção e dependência; evitar cores soltas em estilos isolados. | Cada exceção visível tem justificativa e não duplica um token equivalente. |
| COR-040 | `color.approval_board` / artefato | Renderizar fundos, textos, botões, controles e fotografia numa pequena amostra do projeto. | A paleta é aprovada em uso, com todos os estados necessários. |

### SUP — Superfícies, materiais, bordas e acabamento

Responsável: agente de sistema visual com direção de arte. Dependências: composição, cor, mídia e comportamento. Entrega: regras de materiais e acabamento por papel; não uma mesma caixa arredondada aplicada a todos os assuntos.

| ID | Parâmetro / tipo | Regra de resolução / valor | Teste de aceitação |
| --- | --- | --- | --- |
| SUP-001 | `surface.material_logic` / objeto | Escolher a linguagem material: plana, editorial, translúcida, tátil, técnica ou outra definida por propriedades concretas. | Material corresponde a cor, borda, textura e iluminação explicitamente resolvidas. |
| SUP-002 | `surface.containment_policy` / mapa | Definir quando agrupar com caixa, linha, alinhamento, cor ou espaço. | Cada caixa possui função de agrupamento ou interação; conteúdo editorial pode existir sem card. |
| SUP-003 | `surface.depth_levels` / lista | Definir níveis de plano: página, conteúdo, flutuante e modal somente quando necessários. | Sombra, sobreposição e comportamento correspondem ao nível declarado. |
| SUP-004 | `surface.corner_family` / conjunto | Resolver cantos retos, arredondados ou recortados por linguagem da marca e função. | Componentes relacionados usam a mesma lógica de canto. |
| SUP-005 | `surface.radius_tokens` / mapa | Criar raios para elementos pequenos, cartões e painéis; não usar um raio universal por conveniência. | O raio é proporcional ao tamanho e ao material de cada papel. |
| SUP-006 | `surface.nested_radius` / função | Ajustar raios internos à distância da borda externa; verificar o encaixe óptico. | Cantos de imagem, moldura e fundo concêntricos não apresentam folga irregular. |
| SUP-007 | `surface.border_width` / mapa | Definir espessuras por separação, estado e ornamentação. | Linhas permanecem nítidas e não oscilam acidentalmente entre componentes equivalentes. |
| SUP-008 | `surface.border_sides` / mapa | Escolher borda completa, parcial ou divisória por estrutura. | A borda reforça relação de conteúdo sem criar grade visual desnecessária. |
| SUP-009 | `surface.border_style` / mapa | Usar linha sólida, pontilhada ou tracejada conforme significado e linguagem visual. | Estilo distinto comunica diferença concreta, como área de upload ou metadado técnico. |
| SUP-010 | `surface.shadow_model` / objeto | Definir número de camadas, deslocamento, dispersão e opacidade por nível. | A sombra reforça profundidade e não forma halo acidental em todos os elementos. |
| SUP-011 | `surface.light_direction` / vetor ou nulo | Quando houver materialidade, alinhar iluminação de sombras, ilustrações e objetos. | A direção de luz é consistente ou a exceção é intencional. |
| SUP-012 | `surface.inset_effect` / objeto ou nulo | Usar relevo interno apenas quando ajudar a distinguir superfície, estado ou material. | O efeito não é confundido com um campo desabilitado ou com baixa resolução. |
| SUP-013 | `surface.translucency` / objeto ou nulo | Definir opacidade, fundo e borda de superfícies translúcidas. | Conteúdo atrás da superfície não reduz a leitura abaixo do requisito. |
| SUP-014 | `surface.backdrop_blur` / valor ou nulo | Resolver desfoque por material e contexto; prever aparência sem suporte e custo de renderização. | A interface continua utilizável sem o efeito e durante rolagem. |
| SUP-015 | `surface.texture` / ativo ou procedimento | Escolher textura pela identidade: grão, papel, grade ou outra; registrar escala e opacidade. | A textura não prejudica texto, não produz repetição evidente indesejada e tem arquivo/procedimento real. |
| SUP-016 | `surface.pattern_density` / função | Definir repetição, escala, contraste e recorte de padrões por tamanho de área. | O padrão não vira ruído dominante no celular nem desaparece onde tem função. |
| SUP-017 | `surface.mask_geometry` / especificação | Definir máscaras por coordenadas proporcionais ou SVG com comportamento responsivo. | O assunto principal permanece visível e os cantos não quebram com redimensionamento. |
| SUP-018 | `surface.clip_ownership` / mapa | Distinguir contêiner que recorta mídia de contêiner que precisa exibir sombra, foco ou tooltip. | Foco, popover e sombras necessárias não são cortados por `overflow` acidental. |
| SUP-019 | `surface.blend_mode` / enum ou nulo | Aplicar modo de mistura somente quando o fundo e os estados forem controlados. | O elemento permanece compreensível em todas as superfícies previstas. |
| SUP-020 | `surface.edge_contrast` / objeto | Resolver separação de borda para imagens claras, cards sobre fundo similar e painéis sobrepostos. | Limites necessários à compreensão são visíveis sem excesso de molduras. |
| SUP-021 | `surface.optical_alignment` / mapa | Permitir correções ópticas pequenas em ícones, marca e contornos, registradas por componente. | O alinhamento visual melhora sem destruir a grade ou produzir valores arbitrários repetidos. |
| SUP-022 | `surface.decorative_motif` / objeto | Definir um motivo próprio ligado ao conteúdo ou à identidade: gesto, símbolo, linha, recorte ou padrão. | O motivo é reconhecível, possui função compositiva e não domina todos os blocos. |
| SUP-023 | `surface.motif_distribution` / mapa | Escolher onde o motivo aparece, varia e desaparece ao longo da narrativa. | Há continuidade visual sem repetição automática em toda seção. |
| SUP-024 | `surface.metadata_treatment` / objeto | Definir como numeração, datas, categorias e índices participam da composição. | Os metadados possuem alinhamento, contraste e densidade consistentes. |
| SUP-025 | `surface.section_dividers` / conjunto | Resolver separação entre temas por linha, espaço, imagem ou mudança de superfície. | As fronteiras correspondem à estrutura narrativa e não a cada bloco de código. |
| SUP-026 | `surface.icon_language` / objeto | Definir preenchimento, espessura de traço, terminais, cantos e proporção dos ícones. | Ícones próximos pertencem à mesma família visual ou têm funções claramente distintas. |
| SUP-027 | `surface.icon_geometry` / mapa | Definir caixa, área ocupada e alinhamento óptico por tamanho; preservar `viewBox` coerente. | Ícones de mesma função aparentam tamanho equivalente e não ficam espremidos. |
| SUP-028 | `surface.badge_treatment` / objeto | Resolver texto, tamanho, borda e cor de etiquetas por significado. | A etiqueta não parece botão quando não é interativa. |
| SUP-029 | `surface.avatar_system` / objeto | Definir proporção, recorte, tamanho, borda e relação de sobreposição dos retratos. | Todos os avatares existem e mantêm rostos identificáveis no enquadramento. |
| SUP-030 | `surface.logo_treatment` / objeto | Definir área de respiro, escala óptica e fundos de marcas; preservar proporção. | Logos não são distorcidos para preencher caixas idênticas. |
| SUP-031 | `surface.skeleton_geometry` / mapa condicional | Desenhar carregamento com geometria próxima do conteúdo final quando o carregamento exigir skeleton. | A substituição pelo conteúdo não desloca a estrutura de forma evitável. |
| SUP-032 | `surface.selection_style` / objeto | Definir seleção de texto e item selecionado de acordo com contraste e sistema visual. | O texto selecionado permanece legível e seleção não é confundida com erro. |
| SUP-033 | `surface.image_seams` / regra | Definir bordas, continuidade e espaçamento entre mídias adjacentes ou colagens. | Não há frestas acidentais, diferenças de raio ou fundos sobrando entre imagens. |
| SUP-034 | `surface.finish_at_scale` / matriz | Inspecionar contornos, SVGs, sombras e padrões em escala normal e ampliação. | A qualidade do acabamento não depende de uma única redução da screenshot. |

### CTL — Anatomia visual de navegação, ações e formulários

Responsável: agente de componentes com integração de tipografia, cor e comportamento. Os parâmetros só são ativados quando o controle existir no escopo.

| ID | Parâmetro / tipo | Regra de resolução / valor | Teste de aceitação |
| --- | --- | --- | --- |
| CTL-001 | `control.action_hierarchy` / mapa | Definir ação principal, secundária e auxiliar por contexto, considerando o próximo passo do visitante. | O tratamento visual identifica a prioridade sem tornar toda ação primária. |
| CTL-002 | `control.button_anatomy` / objeto | Resolver texto, ícone, alinhamento, altura, padding, raio, borda e estado de cada família de botão. | O botão está completo, não depende de posicionamento isolado por página e responde aos estados previstos. |
| CTL-003 | `control.button_size_model` / função | Escolher largura por conteúdo, preenchimento do contêiner ou largura editorial justificada. | Rótulos reais e traduções cabem sem comprimir ou cortar conteúdo. |
| CTL-004 | `control.hit_area` / dimensões | Definir área de interação considerando toque e precisão; registrar separação entre área visível e área clicável. | O alvo pode ser acionado no dispositivo previsto sem atingir o controle vizinho. |
| CTL-005 | `control.icon_text_gap` / token | Resolver espaçamento e baseline entre ícone e texto por tamanho de controle. | O conjunto parece uma unidade e o ícone não fica colado ou solto. |
| CTL-006 | `control.directional_icons` / regra | Usar direção de ícone conforme ação: avanço, expansão, download ou externo. Considerar direção de leitura quando aplicável. | O ícone não contradiz o resultado da ação. |
| CTL-007 | `control.microcopy_budget` / objeto | Estabelecer rótulo curto mas específico para a ação; incluir contexto adjacente quando o texto do botão sozinho for insuficiente. | O visitante consegue antecipar o destino ou resultado sem ler uma nota técnica. |
| CTL-008 | `control.busy_state` / objeto | Definir rótulo, indicador, preservação de largura e prevenção de envio duplicado durante processamento. | A ação comunica andamento e mantém posição estável. |
| CTL-009 | `control.result_state` / mapa | Planejar feedback de sucesso, falha recuperável e indisponibilidade. | O estado informa o que aconteceu e permite continuar quando aplicável. |
| CTL-010 | `control.header_composition` / objeto | Resolver posição relativa de marca, navegação e ação considerando o equilíbrio do topo. | A composição permanece coerente quando um rótulo de menu cresce. |
| CTL-011 | `control.header_behavior` / enum | Escolher fluxo normal, sticky, fixo ou comportamento por rolagem por utilidade e espaço disponível. | Conteúdo e âncoras não ficam ocultos; o comportamento não é imposto automaticamente a todo site. |
| CTL-012 | `control.nav_information` / mapa | Agrupar itens por tarefa ou conteúdo real; decidir quando existe navegação secundária. | Os nomes e grupos correspondem às páginas implementadas. |
| CTL-013 | `control.nav_density` / objeto | Definir largura, espaçamento, número de itens visíveis e condição de colapso pelo conteúdo. | O menu muda de composição antes de colidir, sem corte silencioso de links. |
| CTL-014 | `control.menu_panel` / objeto | Definir origem, largura, altura máxima, colunas, superfície e relação com a página. | O painel cabe na tela e todo item permanece acessível em rolagem e teclado. |
| CTL-015 | `control.breadcrumbs` / objeto ou nulo | Usar caminho hierárquico quando ajudar navegação entre níveis; resolver separadores e truncamento. | O caminho corresponde à hierarquia real e links voltam aos níveis corretos. |
| CTL-016 | `control.form_grouping` / objeto | Agrupar campos por informação necessária ao fluxo e definir ordem de preenchimento. | A disposição ajuda a tarefa e não reproduz uma grade simétrica sem sentido. |
| CTL-017 | `control.field_anatomy` / objeto | Resolver rótulo persistente, campo, descrição, indicação de obrigatoriedade e mensagem de validação. | O usuário entende o campo antes e depois de começar a digitar. |
| CTL-018 | `control.input_dimensions` / tokens | Definir altura, padding, tamanho de texto e largura por tipo de valor. | Dados plausíveis não ficam cortados e a área de foco é visível. |
| CTL-019 | `control.field_state_style` / mapa | Resolver default, hover, foco, preenchido, inválido, desabilitado e somente leitura. | Os estados possuem semântica e aparência coerentes, sem depender apenas da cor. |
| CTL-020 | `control.validation_placement` / regra | Definir quando validar e onde mostrar mensagem, mantendo relação com o campo. | Mensagem longa cabe no celular e não afasta a ação de correção do campo responsável. |
| CTL-021 | `control.help_disclosure` / objeto | Usar ajuda contextual quando uma decisão exigir explicação; escolher texto visível, expansão ou tooltip conforme a importância. | Informação essencial não depende de hover inexistente no toque. |
| CTL-022 | `control.option_selection` / objeto | Escolher radio, checkbox, select ou outro controle conforme exclusividade, quantidade e contexto. | A aparência comunica seleção única ou múltipla de forma correta. |
| CTL-023 | `control.search_feedback` / estados | Planejar entrada, digitação, resultados, nenhum resultado, erro e limpeza quando houver busca. | O estado sem resultado permite reformular a consulta e não parece uma página quebrada. |
| CTL-024 | `control.filter_composition` / objeto | Definir ordem, agrupamento, contador, seleção e limpeza dos filtros de conteúdo. | Os filtros correspondem a atributos existentes e a seleção não se perde sem motivo. |
| CTL-025 | `control.pagination_model` / enum | Resolver paginação, carregar mais ou fluxo contínuo segundo conteúdo, retorno e navegação. | O visitante consegue continuar e retornar sem perder orientação. |
| CTL-026 | `control.overlay_anatomy` / objeto | Definir área, fechamento, título, conteúdo e ação de modal ou drawer quando necessário. | O painel mantém foco apropriado, permite fechamento e não exige precisão impossível no celular. |
| CTL-027 | `control.accordion_anatomy` / objeto | Resolver pergunta, indicação de expansão, conteúdo, divisórias e comportamento de abertura. | O conteúdo completo pode ser acessado por toque e teclado sem depender de animação. |
| CTL-028 | `control.tab_anatomy` / objeto | Resolver trilha, item ativo, painel e navegação; diferenciar abas de links para outras páginas. | A troca preserva contexto e a aparência corresponde ao comportamento implementado. |
| CTL-029 | `control.carousel_controls` / objeto | Definir setas, indicadores, arraste, pausa e alternativa de navegação quando houver carrossel. | Todos os itens podem ser alcançados; movimento automático não impede leitura. |
| CTL-030 | `control.toasts_notices` / objeto | Escolher mensagens inline, toast ou aviso persistente conforme duração e importância. | Informação necessária não desaparece antes de poder ser compreendida ou recuperada. |
| CTL-031 | `control.pricing_selection` / objeto | Resolver estados de plano, periodicidade, moeda, inclusão e ação quando houver oferta comercial. | A seleção visual altera o conteúdo correto e preserva a clareza do valor. |
| CTL-032 | `control.comparison_reading` / objeto | Definir títulos de linha/coluna, marcações e transformação mobile para comparações. | A comparação mantém contexto no celular e não exige adivinhar a qual plano um dado pertence. |
| CTL-033 | `control.data_row_actions` / objeto | Separar ação da linha, ação de item e seleção em listas de dados. | Um clique não executa acidentalmente duas ações concorrentes. |
| CTL-034 | `control.footer_tasks` / mapa | Organizar rodapé por orientação, contato e informações efetivamente necessárias. | Links têm destinos implementados e a composição não vira depósito de itens repetidos. |

### Fontes técnicas deste bloco

- [F1] W3C, WCAG 2.2, Understanding SC 1.4.3: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html. As razões de contraste citadas em COR-031 são do critério; as demais faixas de design deste bloco são decisões propostas.
- [F2] MDN, `clamp()`: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/clamp. Referência para limites e interpolação; a função não escolhe valores de projeto.
- [F3] MDN, `@font-face`: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face. Referência para declaração e arquivos de fonte.
- [F4] MDN, `Document.fonts`: https://developer.mozilla.org/en-US/docs/Web/API/Document/fonts. Aguardar fontes usadas e layout não substitui verificar a família e os pesos esperados.



---

## Parâmetros de conteúdo, demonstrações, mídia e componentes

### Contrato deste domínio

Aplicação: criação de websites originais. Resolver cada parâmetro a partir do produto, do público, do conteúdo disponível e da composição escolhida para o projeto. As decisões deste domínio alimentam o contrato compartilhado; não definem uma sequência obrigatória de seções nem uma estética universal.

Cada decisão usa o registro comum: `catalog_id`, `decision_id`, `owner`, `value`, `decision_note`, dependências com revisão, escopo, critérios, evidências e `status`. Os estados canônicos são `pending`, `decided`, `implemented`, `verified`, `blocked` e `not_applicable`. Uma intenção ainda não implementada não recebe `verified`; inaplicabilidade exige motivo. O tamanho do texto e a escolha da mídia são decisões conjuntas com tipografia e layout. O agente de copy não altera a fonte para acomodar uma frase; o agente de layout não remove conteúdo para encerrar uma seção.

Tipos de conteúdo: `real` para informação comprovada do negócio; `demo` para pessoas, empresas, resultados e dados fictícios destinados a demonstrar o projeto; `illustrative` para recursos visuais que explicam ou ambientam uma ideia sem representar prova do negócio. Essa classificação permanece no modelo de dados e determina a identificação necessária na interface.

### CPY — Conteúdo e copy vinculados à composição

| ID | Parâmetro/tipo | Regra de resolução/valor | Teste de aceitação |
| --- | --- | --- | --- |
| CPY-001 | `content_intent: object` | Definir, para cada página, a decisão que o visitante deve conseguir tomar, a informação necessária e a ação correspondente. Formular a intenção com verbo e objeto concretos. | O conteúdo entregue permite executar a decisão declarada e o CTA principal conduz à ação correspondente. |
| CPY-002 | `audience_vocabulary: string[]` | Resolver termos de produtos, serviços, dores e tarefas com linguagem do público informado. Registrar termos técnicos que exigem definição e termos próprios da marca que precisam de contexto. | Na revisão interna, o avaliador identifica a oferta e sua terminologia pelos títulos e rótulos, registrando a conclusão como inspeção. Compreensão pelo público só é declarada validada quando houver teste com participantes e evidência correspondente. |
| CPY-003 | `entry_knowledge: enum + notes` | Classificar o que o visitante já sabe ao chegar: problema, categoria, produto ou oferta. Determinar quais informações precisam aparecer antes de solicitar uma decisão. | A página não exige conhecimento que seu próprio ponto de entrada ainda não forneceu. |
| CPY-004 | `main_message: string` | Escrever uma mensagem principal que articule o que é oferecido, para quem ou para qual situação e qual benefício concreto será discutido. Distribuir partes entre título, texto e mídia quando a composição exigir. | A combinação visível no início esclarece a oferta; nenhum elemento isolado precisa concentrar toda a explicação. |
| CPY-005 | `offer_definition: object` | Preencher entrega, escopo, destinatário, modalidade e ação comercial. Se algum campo ainda for uma hipótese do projeto, mantê-lo identificado no contrato. | A copy não vende uma entrega que não exista no escopo definido e permite distinguir o produto de sua categoria geral. |
| CPY-006 | `locale: locale_code` | Definir idioma, variante regional, moeda, separadores numéricos, unidades, fuso e formas de tratamento pertinentes ao público. Aplicar o mesmo conjunto à interface e aos dados. | Preços, datas, horários, medidas e textos usam convenções coerentes em todas as rotas. |
| CPY-007 | `voice_register: object` | Resolver grau de formalidade, extensão das frases, tratamento do leitor e densidade técnica. Associar cada decisão a exemplos aprovados do próprio projeto. | Títulos, botões, mensagens de erro e páginas internas parecem escritos pela mesma marca. |
| CPY-008 | `specificity_fields: string[]` | Para cada bloco comercial, selecionar detalhes úteis: material, procedimento, localização, quantidade, prazo confirmado, condição ou recurso. Preencher apenas os detalhes pertinentes à decisão daquele bloco. | A seção contém ao menos um detalhe concreto da oferta, com valor, condição, exemplo ou escopo verificável. Esse detalhe ajuda a decisão e não precisa ser exclusivo da empresa. A originalidade da apresentação não autoriza inventar diferenças comerciais. |
| CPY-009 | `claim_reference: object[]` | Associar afirmações verificáveis a dado fornecido, fonte pública pertinente, documento do negócio ou classificação demo. Manter superlativos, números e garantias dependentes dessa origem. | Toda afirmação factual relevante tem origem identificável; afirmação demo permanece distinguível da informação real. |
| CPY-010 | `heading_semantics: tree` | Definir a hierarquia de títulos pela estrutura do documento. Definir a escala visual em campo separado; um título semântico não recebe tamanho grande automaticamente. | A ordem do documento faz sentido e a hierarquia visual corresponde à intenção da composição, inclusive quando texto pequeno exerce papel de título principal. |
| CPY-011 | `heading_scan_value: string` | Fazer cada título informar o assunto, a conclusão ou a decisão da seção. Quando o título for expressivo, garantir contexto imediato por categoria, texto ou imagem. | Ao ler somente os títulos e seus contextos imediatos, o avaliador identifica a progressão do conteúdo. |
| CPY-012 | `headline_visual_budget: object` | Definir largura da caixa, quantidade desejada de linhas e limites de ocupação por breakpoint em parceria com tipografia e layout. O orçamento deriva da composição, não de um limite global de caracteres. | O título cabe nos estados aprovados sem sobreposição, corte não previsto ou redução silenciosa de fonte. |
| CPY-013 | `headline_wrap_policy: enum + map` | Escolher quebra natural, agrupamento semântico ou quebra editorial explícita conforme conteúdo e idioma. Definir as exceções por faixa de largura. | A quebra preserva unidades de sentido e continua válida nas larguras intermediárias verificadas. |
| CPY-014 | `line_end_quality: ruleset` | Definir critérios locais para palavras isoladas, fragmentos de datas, preço e unidade separados, ou última linha visualmente desequilibrada. Resolver com conteúdo e largura antes de alterar a escala. | Os casos previstos aparecem corretamente nas capturas e não dependem de espaços artificiais espalhados pelo texto. |
| CPY-015 | `supporting_text_job: enum + string` | Atribuir ao texto de apoio uma função: esclarecer mecanismo, delimitar escopo, responder objeção ou explicar consequência. Acrescentar uma informação além do título. | Remover o apoio elimina uma informação útil; ele não repete o título em mais palavras. |
| CPY-016 | `content_density: object` | Definir quantidade de ideias, parágrafos, linhas e metadados adequada à função do bloco. Distribuir informação entre níveis de leitura sem excluir detalhes necessários. | A composição mantém espaço de leitura e conteúdo suficiente para a decisão; a densidade varia com a função da seção. |
| CPY-017 | `content_block_model: object[]` | Modelar texto corrido, lista, legenda, tabela, citação, nota e dado como estruturas distintas. Escolher cada estrutura pelo tipo de informação que precisa ser compreendido. | A interface apresenta relações comparativas como comparação, sequência como sequência e narrativa como narrativa. |
| CPY-018 | `cta_action_verb: string` | Escolher um verbo que descreva a próxima ação real: consultar, comparar, agendar, calcular, solicitar, comprar ou equivalente pertinente. Resolver verbos vagos com o contexto próximo. | O comportamento após o clique corresponde ao verbo apresentado. |
| CPY-019 | `cta_action_object: string` | Identificar o objeto da ação quando o contexto não for suficiente. Ajustar a extensão do rótulo à largura disponível sem eliminar o sentido necessário. | O visitante distingue ações diferentes sem abrir seus destinos para descobrir o propósito. |
| CPY-020 | `cta_destination_contract: object` | Associar rótulo, destino, tipo de navegação e estado esperado após a ação. Tratar âncora, página, modal, ligação e operação de dados como comportamentos diferentes. | Cada CTA relevante é executado na verificação e termina no estado prometido. |
| CPY-021 | `cta_hierarchy: ordered_list` | Ordenar ação principal, alternativa e ação auxiliar por intenção da página. Resolver a apresentação visual junto ao layout; a hierarquia pode mudar conforme o contexto da seção. | A ação prioritária permanece identificável e botões vizinhos representam opções distintas. |
| CPY-022 | `cta_reassurance: optional_object` | Inserir informação próxima da ação somente quando ela resolver dúvida concreta sobre prazo, compromisso, entrega, custo ou procedimento. Usar a condição real ou a condição demo identificada. | O texto próximo do botão explica uma consequência da ação e não promete condição ausente do sistema. |
| CPY-023 | `link_label: string` | Definir rótulo de link que permaneça compreensível no contexto do componente. Para links repetidos, associar a identificação do item na semântica e na estrutura. | Links de itens diferentes têm destino correto e podem ser diferenciados durante navegação assistida. |
| CPY-024 | `field_label: string` | Nomear cada campo pela informação solicitada. Distinguir obrigatório, opcional e exemplos de formato quando essas diferenças alterarem o preenchimento. | O significado do campo continua visível depois que o usuário começa a digitar. |
| CPY-025 | `placeholder_role: enum` | Usar placeholder para exemplo de formato ou pista breve, quando útil. Preservar o rótulo e qualquer instrução necessária fora do campo. | Um valor digitado não apaga a única instrução necessária para completar a tarefa. |
| CPY-026 | `validation_message: map` | Escrever mensagens por erro reconhecido: ausência, formato, limite, conflito ou falha de serviço. Informar o campo afetado e a ação possível em linguagem do usuário. | Cada erro provocado no teste exibe mensagem pertinente e mantém os dados que ainda são válidos. |
| CPY-027 | `empty_state_content: object` | Definir motivo compreensível para o estado vazio e a próxima ação útil. Separar coleção ainda sem itens, busca sem resultado e conteúdo indisponível. | O estado vazio é apresentado intencionalmente e oferece uma saída pertinente ao motivo registrado. |
| CPY-028 | `loading_content: object` | Determinar quando indicar processamento, qual operação está ocorrendo e se existe progresso conhecido. Usar valores de progresso apenas quando produzidos pela operação. | A interface não anuncia conclusão durante carregamento e não mostra porcentagens inventadas como medição real. |
| CPY-029 | `success_content: object` | Definir confirmação e próximo passo conforme o resultado obtido: registro salvo, solicitação recebida, arquivo preparado ou simulação concluída. | A mensagem é exibida somente após o estado correspondente ser confirmado. |
| CPY-030 | `error_recovery_content: object` | Para cada falha recuperável, escrever motivo útil e ação disponível: tentar novamente, corrigir dado, escolher outra opção ou contatar um canal existente. | O controle sugerido existe, funciona e não apaga trabalho do usuário sem necessidade. |
| CPY-031 | `proof_context: object` | Apresentar números e resultados com unidade, intervalo, população ou escopo necessários à interpretação. Distinguir resultado individual, agregado, estimativa e demonstração. | O dado visível não depende de uma interpretação mais favorável do que a origem permite. |
| CPY-032 | `price_conditions: object` | Resolver moeda, valor, periodicidade, unidade de cobrança e inclusões pertinentes. Explicitar condições que mudam o total ou o compromisso apresentado. | Card, detalhe e próxima etapa exibem condições compatíveis e não contradizem a oferta escolhida. |
| CPY-033 | `editorial_metadata: object` | Definir autor, categoria, data, atualização e tempo estimado de leitura somente quando fizerem parte do produto editorial. Registrar método de estimativa quando o valor for calculado. | Os metadados estão preenchidos, são coerentes com o conteúdo e mantêm formato uniforme. |
| CPY-034 | `localization_fit: object` | Reservar adaptação de extensão, plural, ordem e unidades para cada idioma entregue. Priorizar clareza local sobre tradução literal de um rótulo inadequado. | As versões testadas não apresentam texto cortado, combinações gramaticais quebradas ou moeda incorreta. |
| CPY-035 | `text_fit_resolution_order: ordered_list` | Corrigir primeiro conteúdo redundante, agrupamento semântico e largura disponível; depois revisar a composição. Alterar tamanho ou tracking somente com o responsável por tipografia. | A correção preserva o papel visual do texto e fica registrada no contrato compartilhado. |
| CPY-036 | `copy_readiness: enum` | Classificar conteúdo como rascunho, decidido, implementado ou verificado. Exigir strings completas, sem instruções ao executor, antes de aprovar a seção para entrega. | Busca no conteúdo renderizado não encontra texto de montagem, marcadores de tarefa ou frases esperando preenchimento. |

### DEM — Dados demonstrativos completos e coerentes

| ID | Parâmetro/tipo | Regra de resolução/valor | Teste de aceitação |
| --- | --- | --- | --- |
| DEM-001 | `content_origin: enum(real,demo,illustrative)` | Classificar registros e ativos pela sua origem. `real` exige origem verificável; `demo` permite entidades e acontecimentos fictícios; `illustrative` representa uma ideia sem declarar ocorrência real. | A classificação armazenada corresponde à apresentação visual e ao significado que o componente transmite. |
| DEM-002 | `demo_disclosure: object` | Definir rótulo visível e local de identificação para conteúdo que possa ser confundido com cliente, resultado, avaliação ou operação real. Aplicar uma identificação suficiente ao componente ou conjunto claramente delimitado. | O rótulo permanece legível em celular e desktop e não depende de uma nota escondida em outra página. |
| DEM-003 | `demo_required_fields: schema` | Derivar campos obrigatórios do componente final: pessoa, função, empresa, texto, mídia, metadados e outros dados necessários à composição escolhida. Preencher cada campo aplicável. | A versão demonstrativa possui a mesma estrutura útil de uma versão com dados reais. |
| DEM-004 | `demo_record_count: integer` | Criar quantidade de registros suficiente para preencher a composição, exercitar paginação ou carrossel quando existirem e representar os estados previstos. O número deriva do projeto. | Nenhum espaço previsto fica vazio por falta de material e os controles exercitados têm registros correspondentes. |
| DEM-005 | `demo_entity_model: object` | Definir um pequeno universo coerente de pessoas, empresas, serviços, projetos e relações. Reutilizar os identificadores nas diferentes páginas do mesmo projeto. | Uma entidade mantém nome, cargo, imagem e relações compatíveis em todas as aparições. |
| DEM-006 | `demo_person_identity: object` | Criar nomes, funções e perfis fictícios adequados ao contexto do site. Associar a identificação demo ao componente para que a identidade não opere como endosso real. | Pessoa, função, organização e relato têm relação plausível entre si e permanecem classificados como demonstração. |
| DEM-007 | `demo_portrait_asset: asset_id` | Quando o componente escolhido incluir retrato, produzir ou selecionar a imagem correspondente e materializar o arquivo. Monograma, atribuição textual ou ausência de retrato exigem uma variante intencional da composição. Não substituir silenciosamente uma foto prevista. | A variante escolhida está completa. Retratos previstos carregam de arquivos existentes; monogramas ou atribuições textuais aparecem apenas quando escolhidos pela composição, nunca como fallback involuntário por falta de mídia. |
| DEM-008 | `demo_media_identity: object` | Distinguir retrato fictício, imagem de ambientação e evidência operacional. Fotos ilustrativas não são apresentadas como registro de equipe, cliente, instalação ou resultado real. | A função da imagem e o rótulo do conjunto permitem compreender seu caráter demonstrativo. |
| DEM-009 | `demo_testimonial_body: string` | Escrever um relato completo sobre uma experiência fictícia específica do produto demonstrado. Incluir tarefa, aspecto percebido e consequência compatível, com extensão adequada à composição. | O card contém um depoimento utilizável no layout e identificação de demonstração; não contém apenas uma instrução para adicionar depoimento. |
| DEM-010 | `demo_testimonial_attribution: object` | Preencher nome, função e organização fictícia conforme a estrutura do componente. Escolher um retrato consistente com o registro sem usar a identidade de uma pessoa pública como endosso. | A atribuição está completa e o mesmo registro acompanha seu texto e sua imagem durante mudanças de estado. |
| DEM-011 | `demo_result_metrics: object[]` | Criar métricas demonstrativas apenas quando a composição exigir resultados. Definir unidade, base, período e relação matemática coerentes e manter identificação demo junto ao conjunto. | Os valores podem ser recalculados quando derivados e não aparecem como resultados comprovados do negócio real. |
| DEM-012 | `demo_company_marks: asset_id[]` | Quando empresas fictícias forem necessárias, criar marcas visuais próprias coerentes com seus nomes e setores. Usar arquivos válidos, com versões para os fundos em que aparecem. | Os logos existem, permanecem legíveis no tamanho de uso e não simulam parceria real com marcas conhecidas. |
| DEM-013 | `demo_contact_data: object` | Resolver canais de demonstração com destinos controlados pelo projeto ou ações explicitamente simuladas. Não vincular telefone, e-mail ou endereço inventado a uma pessoa real. | Clicar em contato de demonstração não envia dados a destinatário não definido pelo projeto. |
| DEM-014 | `demo_pricing_data: object` | Definir valores, periodicidade, itens incluídos e diferenças entre planos fictícios de maneira consistente. Manter o caráter demonstrativo quando a oferta ainda não existir. | Comparação, resumo e ação exibem o mesmo valor e a mesma condição do registro escolhido. |
| DEM-015 | `demo_timeline: object` | Construir datas e sequências coerentes com a narrativa: início, entregas, publicação e resultado. Resolver fuso e formato conforme o projeto. | Não há resultado anterior ao evento que o gerou nem datas contraditórias entre card e detalhe. |
| DEM-016 | `demo_ratings: object` | Se o componente usar notas, definir escala, contagem e distribuição de exemplo. Vincular médias aos registros gerados e identificar o conjunto como demonstrativo. | Média, quantidade e notas individuais são compatíveis; nenhuma contagem fictícia aparece como prova real. |
| DEM-017 | `demo_chart_dataset: table` | Fornecer um conjunto completo de dados de exemplo com dimensões, unidades e período. Vincular legenda e título ao significado real das colunas. | O gráfico é produzido pelos dados declarados e o estado demo acompanha sua apresentação. |
| DEM-018 | `demo_case_study: object` | Desenvolver caso fictício com contexto, objetivo, restrições, processo, entregas, imagens e resultado de exemplo quando pertinente. Manter coerência entre resumo e página detalhada. | Abrir o caso apresenta conteúdo completo e o identifica como demonstração, sem páginas de detalhe vazias. |
| DEM-019 | `demo_download_payload: file_id` | Para demonstrar um download, criar um arquivo de exemplo utilizável com conteúdo correspondente ao rótulo. A identificação demo deve acompanhar o material quando necessária. | O botão entrega um arquivo existente, abrível e pertinente ao que foi anunciado. |
| DEM-020 | `demo_action_behavior: state_machine` | Implementar interações demonstrativas com estados locais ou ambiente de teste quando essa for a entrega prevista. Diferenciar sucesso de simulação de confirmação de uma operação real. | Formulários e controles demonstram o fluxo completo sem afirmar envio, cobrança ou salvamento remoto não executado. |
| DEM-021 | `demo_relational_integrity: ruleset` | Vincular entidades por identificadores estáveis. Relacionar projeto ao cliente, item ao plano, pessoa ao relato e mídia ao registro correspondente. | Filtros, detalhes e componentes relacionados não misturam registros nem apresentam entidades inexistentes. |
| DEM-022 | `demo_content_variation: matrix` | Variar extensão, assunto, composição de imagem e tipo de registro dentro dos limites suportados pelo design. Usar variedade para exercitar o componente, preservando coerência editorial. | O layout funciona com conteúdos curtos, médios e longos previstos e não depende de todos os textos terem a mesma extensão. |
| DEM-023 | `demo_avatar_consistency: map` | Atribuir uma imagem por identidade e reutilizá-la quando a mesma pessoa aparecer em card, detalhe, comentários ou painel. Resolver variantes de corte pelo mesmo ativo. | Nenhuma pessoa troca de rosto entre estados e nenhuma foto duplicada representa identidades diferentes sem motivo definido. |
| DEM-024 | `demo_faq_dataset: object[]` | Preencher perguntas concretas sobre a oferta de demonstração e respostas compatíveis com suas condições. Responder dúvidas de uso, escopo e procedimento presentes no produto. | Todos os itens têm resposta completa e não contradizem preços, recursos ou ações exibidos em outras áreas. |
| DEM-025 | `demo_search_filter_coverage: matrix` | Distribuir registros entre categorias e atributos necessários para testar busca, filtros, ordenação e estados vazios, quando esses recursos existirem. | Os controles mudam os resultados de forma observável e os estados previstos podem ser reproduzidos. |
| DEM-026 | `demo_visibility_persistence: ruleset` | Preservar identificação demo ao abrir detalhes, mudar slides, aplicar filtros, compartilhar visualizações ou acessar links diretos. Definir a indicação no nível adequado da entidade. | Nenhum caminho de navegação faz conteúdo demonstrativo parecer informação real por perder seu contexto. |
| DEM-027 | `demo_to_real_replacement: mapping` | Definir quais campos e ativos precisam ser substituídos para trocar um registro demo por real. Alterar origem somente depois de associar os dados e a evidência reais. | A substituição mantém o layout e remove identificação demo apenas do conteúdo que efetivamente passou a ser real. |
| DEM-028 | `demo_readiness_gate: checklist` | Exigir strings completas, entidades coerentes, mídias existentes, links funcionais e estados testados para aprovar a demonstração. Aplicar o mesmo cuidado visual dos componentes reais. | A inspeção encontra zero campos necessários vazios, zero ativos ausentes e zero ações prometidas sem comportamento definido. |

### MID — Direção de mídia e produção de ativos

| ID | Parâmetro/tipo | Regra de resolução/valor | Teste de aceitação |
| --- | --- | --- | --- |
| MID-001 | `media_function: enum + note` | Atribuir à mídia função de demonstrar produto, provar um detalhe, explicar um mecanismo, situar uma experiência, identificar uma pessoa ou estabelecer atmosfera. | A imagem possui relação identificável com a informação ou intenção do bloco onde aparece. |
| MID-002 | `subject_specification: object` | Definir assunto, ação, objeto principal e detalhe relevante. O briefing deve permitir distinguir a imagem desejada de uma foto genérica do setor. | O ativo entregue mostra o assunto e o detalhe definidos, com resolução e enquadramento suficientes para identificá-los. |
| MID-003 | `information_target: string[]` | Registrar o que a mídia precisa tornar compreensível: dimensão, textura, etapa, resultado, interface ou relação entre elementos. Selecionar os detalhes prioritários. | Cada detalhe prioritário permanece visível no tamanho em que a mídia é apresentada. |
| MID-004 | `medium_choice: enum` | Escolher fotografia, ilustração, vídeo, SVG, composição HTML/CSS, gráfico ou captura de produto conforme a informação. Diagramas e valores exatos usam construção controlável. | O formato escolhido consegue representar com precisão o conteúdo necessário e permite a manutenção prevista. |
| MID-005 | `art_direction: object` | Resolver tratamento visual, sensação material, relação entre sujeito e ambiente, contraste e coerência com a marca. Traduzir adjetivos em decisões de luz, cor, plano e textura. | Os ativos formam uma família reconhecível sem depender de aplicar o mesmo filtro a imagens incompatíveis. |
| MID-006 | `shot_scale: enum + subject_ratio` | Escolher detalhe, close, plano médio, conjunto ou panorama segundo a tarefa da mídia. Registrar a ocupação aproximada do assunto na área útil. | O enquadramento revela o detalhe necessário e mantém contexto suficiente para interpretar a cena. |
| MID-007 | `camera_angle: object` | Definir altura, inclinação, orientação e perspectiva da câmera quando esses atributos alterarem compreensão ou identidade visual. Coordenar ângulos de uma mesma série. | As imagens de uma série têm perspectiva intencional e o produto não fica deformado de maneira incompatível com sua função. |
| MID-008 | `lighting_model: object` | Definir origem, direção, dureza, temperatura e contraste da luz. Associar iluminação a material, ambiente e legibilidade do assunto. | A luz evidencia o assunto principal e as imagens relacionadas não parecem capturadas sob direções artísticas incompatíveis. |
| MID-009 | `media_color_relationship: object` | Definir relação entre cores da mídia e cores da interface: continuidade, contraste, neutralidade ou acento. Preservar cores necessárias à identificação fiel de produto real. | A mídia sustenta a composição sem produzir uma cor concorrente não prevista ou alterar característica essencial do produto. |
| MID-010 | `material_rendering: object` | Especificar propriedades visíveis relevantes: acabamento, transparência, reflexo, rugosidade, tecido, volume e escala. Aplicar somente o que contribui para a percepção do assunto. | Os materiais apresentados são coerentes com o objeto real ou com a ilustração declarada e não ocultam seu uso. |
| MID-011 | `background_complexity: enum + constraints` | Definir quantidade e contraste de elementos de fundo em função da atenção necessária ao sujeito e ao texto próximo. Resolver o fundo como parte do enquadramento. | O fundo não encobre detalhes importantes nem reduz a leitura de elementos sobrepostos previstos. |
| MID-012 | `environment_context: object` | Selecionar ambiente, objetos secundários e sinais de escala pertinentes ao público e à situação de uso. Evitar cenários desconectados do produto apresentado. | A cena permite entender onde ou como o produto é usado sem criar uma operação fictícia como prova real. |
| MID-013 | `subject_position: normalized_point` | Definir posição do assunto em coordenadas relativas e direção do olhar ou movimento, quando houver. Coordenar a posição com títulos, navegação e outros pesos visuais. | O assunto permanece íntegro nos cortes aprovados e a composição mantém o equilíbrio planejado. |
| MID-014 | `negative_space_region: normalized_rect` | Reservar região de baixa complexidade visual quando texto ou interface precisarem coexistir com a mídia. Definir a região por breakpoint ou produzir variantes. | Texto e controles cabem na região prevista sem depender de uma sombra extrema ou sobreposição que esconda o assunto. |
| MID-015 | `focal_anchor: normalized_point` | Registrar o ponto focal que orienta `object-position`, cortes e variantes. Permitir âncoras diferentes para desktop e celular quando a composição exigir. | O detalhe principal permanece visível em todas as proporções de container aprovadas. |
| MID-016 | `source_aspect_ratio: ratio` | Definir a proporção de produção do ativo com base nos usos previstos. Preferir produzir o enquadramento adequado a exigir recorte destrutivo posterior. | A versão entregue comporta os cortes finais sem perder o assunto ou a informação principal. |
| MID-017 | `crop_map: breakpoint_map` | Especificar proporção do container, `object-fit`, `object-position` e região preservada por faixa de largura. Produzir outra versão quando apenas mudar posição for insuficiente. | As capturas mostram cortes deliberados em cada faixa, sem cabeças, produtos ou textos essenciais cortados por acidente. |
| MID-018 | `safe_regions: normalized_rect[]` | Definir áreas que devem ficar livres para navegação, controles, legendas, indicadores ou elementos fixos. Considerar as combinações de tela e estado previstas. | Nenhum controle necessário cobre o detalhe principal ou se mistura a uma região que comprometa sua identificação. |
| MID-019 | `media_rhythm: ordered_map` | Distribuir imagens de detalhe, contexto, rosto e produto conforme a narrativa visual. Variar escala quando isso estabelecer prioridade ou mudança de assunto. | A sequência apresenta progressão visual e não depende de repetir a mesma imagem em todas as seções. |
| MID-020 | `series_consistency: ruleset` | Definir atributos compartilhados por uma série: tratamento, luz, enquadramento, fundo, proporção ou nível de abstração. Permitir variação de assunto dentro dessa família. | Imagens relacionadas parecem pertencer à mesma produção e continuam individualmente adequadas ao conteúdo. |
| MID-021 | `proof_media_provenance: object` | Associar mídia usada como prova a origem, contexto e registro correspondente. Guardar recorte e tratamento aplicados sem mudar o significado do que é mostrado. | Uma foto de resultado ou instalação pode ser vinculada ao caso declarado e não foi substituída por imagem ilustrativa sem identificação. |
| MID-022 | `illustration_disclosure: optional_label` | Identificar imagem ilustrativa quando o contexto puder fazê-la parecer evidência de produto, pessoa ou resultado real. Resolver a identificação sem ocupar mais espaço que o necessário. | A apresentação permite distinguir ambientação de prova e mantém a composição planejada. |
| MID-023 | `generation_brief: structured_object` | Para mídia gerada, definir assunto, finalidade, enquadramento, luz, materiais, proporção, área de texto, coerência da série e elementos que precisam ser excluídos por incompatibilidade. | O ativo gerado é inspecionado contra o briefing; a existência de um prompt não conta como entrega de imagem. |
| MID-024 | `embedded_text_policy: enum` | Manter textos editáveis e informações exatas em HTML, SVG ou gráfico controlável quando forem conteúdo do produto. Texto integrado artisticamente à mídia exige revisão de grafia e legibilidade. | Rótulos, preços, números e informação necessária não dependem de letras incorretas ou ilegíveis dentro de uma imagem. |
| MID-025 | `asset_manifest: object[]` | Registrar identificador, arquivo, origem, classificação, dimensões, formato, usos, variantes e dependências de cada ativo. Usar nomes estáveis que permitam encontrar o item no projeto. | Cada referência do código resolve para uma entrada do manifesto e para um arquivo ou recurso válido. |
| MID-026 | `asset_integrity: checks` | Verificar existência, decodificação, dimensões válidas e ausência de corrupção antes de aprovar o ativo. Confirmar o caminho usado pela versão entregue. | A interface carrega os ativos sem erros e nenhuma referência aponta apenas para um arquivo planejado. |
| MID-027 | `intrinsic_dimensions: width_height` | Registrar largura e altura do arquivo e declarar proporção apropriada no componente. Preservar o espaço da mídia durante carregamento. | O carregamento da imagem não reorganiza inesperadamente os blocos vizinhos. |
| MID-028 | `display_resolution_budget: object` | Dimensionar a resolução pela maior exibição prevista e pela densidade de pixels atendida. Evitar arquivos insuficientes para o detalhe que precisa ser visto. | O assunto permanece definido nas telas alvo e a variante entregue não contém resolução excessiva sem uso previsto. |
| MID-029 | `encoding_budget: object` | Escolher formato, qualidade e compressão pelo tipo de ativo, transparência, movimento e tamanho de exibição. Estabelecer orçamento do projeto e verificar o resultado visual após compressão. | O arquivo atende ao orçamento decidido sem destruir texto, bordas, textura ou detalhe essencial. |
| MID-030 | `responsive_asset_variants: array` | Produzir variantes por resolução ou por enquadramento quando necessário. Associar cada variante a condições de uso explícitas para evitar seleção arbitrária. | O recurso adequado é carregado em cada faixa testada e o corte corresponde à direção de arte definida. |
| MID-031 | `vector_geometry: object` | Para SVGs e símbolos vetoriais, definir `viewBox`, proporção, espessura, preenchimento, terminações e alinhamento óptico. Preservar a geometria que identifica o símbolo. | O vetor escala com nitidez, não corta traços e mantém coerência com os demais elementos da família. |
| MID-032 | `icon_semantics: map` | Associar cada ícone a ação, categoria ou dado específico. Definir quando precisa de rótulo e quando funciona apenas como apoio visual. | O significado do controle permanece compreensível e ícones com mesma função usam o mesmo desenho. |
| MID-033 | `alternative_text: string_or_empty` | Descrever o conteúdo relevante para a função da mídia. Usar alternativa vazia para decoração sem informação adicional e evitar repetir automaticamente a legenda inteira. | A leitura sem imagem conserva a informação necessária e não produz descrição redundante de elementos puramente decorativos. |
| MID-034 | `video_narrative_role: object` | Definir se o vídeo demonstra uso, ambienta, apresenta processo ou entrega conteúdo principal. Especificar o que precisa ser compreendido pelo movimento. | O vídeo acrescenta informação ou experiência definida e não substitui silenciosamente conteúdo necessário que desaparece sem reprodução. |
| MID-035 | `video_duration: seconds + rationale` | Resolver duração pela ação apresentada e pela necessidade de repetição. Para vídeo ambiente, privilegiar sequência compreensível sem exigir acompanhamento do início ao fim. | A duração permite completar a ação ou ideia definida sem trecho vazio acrescentado apenas para alongar o arquivo. |
| MID-036 | `loop_seam: state_pair` | Definir correspondência entre último e primeiro estado de um vídeo em loop, incluindo posição, iluminação e direção do movimento. Permitir corte explícito quando fizer parte da linguagem escolhida. | A repetição não produz salto acidental, flash ou mudança abrupta incompatível com a intenção registrada. |
| MID-037 | `video_poster: asset_id` | Selecionar ou produzir um quadro que represente o vídeo e funcione como composição estática completa. Usar arquivo existente com o corte aprovado. | A seção continua visualmente resolvida antes da reprodução e quando o vídeo não estiver disponível. |
| MID-038 | `video_crop_map: breakpoint_map` | Planejar enquadramento de vídeo por largura e proporção do container. Verificar a posição do assunto ao longo da sequência, não apenas no primeiro quadro. | Nenhuma etapa essencial sai da área visível nos cortes aprovados. |
| MID-039 | `video_overlay_safe_area: temporal_regions` | Definir onde texto e controles podem aparecer durante toda a sequência. Considerar que o assunto e a luminosidade do fundo mudam com o tempo. | A leitura permanece possível nos quadros relevantes e o movimento não atravessa controles de forma que dificulte seu uso. |
| MID-040 | `audio_behavior: enum + settings` | Definir áudio como conteúdo voluntário ou ausência de áudio para ambientação silenciosa. Coordenar início, controles, legendas e preferências do usuário. | O estado inicial corresponde ao contrato e o visitante consegue compreender o conteúdo essencial sem som quando essa for uma condição de uso. |
| MID-041 | `video_controls: control_set` | Definir reproduzir, pausar, reiniciar, som, legendas e tela cheia conforme o papel do vídeo. Manter controles necessários acessíveis nos dispositivos previstos. | Os controles anunciados funcionam por toque e teclado e refletem o estado real da reprodução. |
| MID-042 | `media_fallback: state_map` | Preparar composição para carregamento, erro, reprodução indisponível e movimento reduzido. Escolher alternativa estática ou conteúdo equivalente adequado ao papel da mídia. | O bloco mantém sentido, proporção e ação principal nos estados alternativos testados. |
| MID-043 | `decoration_construction: enum + spec` | Escolher CSS, SVG, textura ou bitmap para ornamentos conforme precisão, escala e necessidade de alteração. Definir função composicional e custo de renderização do detalhe. | O ornamento ajuda a organizar ou identificar o projeto e não impede leitura, interação ou manutenção do componente. |
| MID-044 | `media_delivery_gate: checklist` | Exigir arquivos finais, variantes, poster quando aplicável, metadados, classificação de origem e integração no componente. Inspecionar a mídia no site já renderizado. | Nenhum ativo necessário permanece como descrição, promessa de geração ou caminho sem conteúdo. |

### CMP — Composição editorial de componentes completos

| ID | Parâmetro/tipo | Regra de resolução/valor | Teste de aceitação |
| --- | --- | --- | --- |
| CMP-001 | `component_decision: object` | Definir qual informação ou decisão justifica cada componente. Escolher sua estrutura depois dessa definição, mantendo relação com o objetivo da página. | O componente possui finalidade identificável e seu conteúdo permite cumprir essa finalidade. |
| CMP-002 | `composition_variation: map` | Distribuir formatos como editorial, demonstração, comparação, galeria, sequência ou coleção conforme a informação. Repetir estrutura quando houver equivalência real de conteúdo. | Seções de funções diferentes não recebem automaticamente a mesma grade de cards. |
| CMP-003 | `proof_format: enum + data` | Escolher caso, imagem comentada, demonstração, resultado contextualizado, documento ou depoimento conforme a evidência disponível. O formato deve permitir examinar o ponto afirmado. | A prova apresenta material específico e seu contexto, em vez de apenas um título que afirma credibilidade. |
| CMP-004 | `project_card_schema: object` | Definir nome, mídia principal, resumo, categoria, contribuição e destino conforme o produto. Priorizar o que permite avaliar aquele projeto sem transformar todos os dados em etiquetas. | O card tem conteúdo completo e link para o registro correspondente. A imagem pertinente é obrigatória quando prevista no contrato visual; uma variante textual é deliberada e não encobre um ativo faltante. |
| CMP-005 | `case_page_schema: object` | Organizar contexto, desafio, decisões, execução, entregas e evidência do resultado quando existente. Escolher formatos visuais conforme o material de cada caso. | A página detalhada expande o card com informação concreta e mantém consistência de identidade, datas e imagens. |
| CMP-006 | `before_after_model: object` | Definir comparabilidade de enquadramento, escala, iluminação e legenda. Escolher apresentação simultânea, sequência ou controle deslizante conforme o detalhe comparado. | O mecanismo funciona no celular e a comparação não depende de condições visuais incompatíveis ou de material demonstrativo não identificado. |
| CMP-007 | `service_taxonomy: tree` | Agrupar serviços pela forma como o público escolhe ou entende a oferta. Distinguir serviço, etapa, especialidade e benefício no modelo de conteúdo. | Categorias não repetem os mesmos itens com rótulos diferentes e ajudam a encontrar a oferta desejada. |
| CMP-008 | `service_detail_schema: object` | Preencher o que está incluído, quando faz sentido, como funciona e como iniciar. Acrescentar imagem, entrega ou demonstração pertinente ao serviço. | A pessoa consegue avaliar adequação e próximo passo sem depender de frases aplicáveis a qualquer serviço. |
| CMP-009 | `process_step_schema: array` | Definir etapas pela transformação efetiva de entrada em saída. Para cada etapa, registrar ação, responsável quando relevante, entrega e condição de avanço. | A sequência explica como o trabalho acontece e evita etapas distintas com o mesmo texto reformulado. |
| CMP-010 | `team_profile_schema: object` | Definir nome, função, atuação e mídia de cada membro quando equipe fizer parte da proposta. Exibir biografia apenas na extensão necessária à decisão do visitante. | Os perfis estão completos, relacionados à oferta e coerentes com sua classificação real ou demo. |
| CMP-011 | `testimonial_schema: object` | Preencher relato, pessoa, papel, organização e evidência de origem quando real. Escolher quais metadados fazem parte da leitura principal e quais são secundários. | O depoimento apresenta conteúdo e atribuição completos; demonstrações mantêm sua identificação. |
| CMP-012 | `testimonial_media_layout: object` | Definir a relação entre atribuição, relato e mídia quando aplicável: foto pequena, retrato vertical, painel lateral, vídeo, monograma ou composição textual. Escolher pela intenção do conjunto e pelo conteúdo disponível. | Relato, atribuição e mídia aplicável pertencem ao mesmo registro em todos os estados. A composição corresponde à variante escolhida e preserva sua identificação real ou demo. |
| CMP-013 | `result_display_schema: object` | Associar valor, unidade, período, base de comparação e significado do resultado. Escolher gráfico, tabela ou destaque numérico conforme a relação que precisa ser compreendida. | O dado pode ser interpretado sem confundir valor absoluto, porcentagem, variação ou multiplicador. |
| CMP-014 | `partner_logo_context: object` | Definir a relação exibida por cada logo: cliente, integração, ferramenta, certificação ou empresa fictícia. Manter contexto adequado ao grupo apresentado. | A seção não transforma ferramentas usadas ou logos demo em endossos comerciais reais. |
| CMP-015 | `pricing_comparison_axis: object` | Diferenciar planos por escopo, capacidade, uso, atendimento ou outra variável real da oferta. Escolher uma comparação que explique para quem cada opção faz sentido. | As diferenças permitem escolher e não se resumem a nomes distintos com recursos idênticos. |
| CMP-016 | `pricing_card_schema: object` | Preencher nome, destinatário, preço ou condição comercial, periodicidade, inclusões, limites e ação aplicáveis. Resolver detalhes extensos com estrutura que preserve compreensão. | Nenhum plano depende de informação essencial ausente para interpretar sua cobrança ou entrega. |
| CMP-017 | `comparison_table_schema: object` | Definir critérios comparáveis, valores normalizados e explicação para diferenças relevantes. Usar linhas e colunas com significado consistente. | Cada célula contém dado pertinente e a comparação continua legível no formato responsivo escolhido. |
| CMP-018 | `faq_question_map: object[]` | Relacionar perguntas a dúvidas sobre escolha, uso, prazo, escopo, pagamento ou procedimento do produto. Ordenar pelo momento da decisão na página. | As perguntas respondem questões específicas que ainda não ficaram resolvidas no conteúdo anterior. |
| CMP-019 | `faq_answer_schema: object` | Entregar resposta direta seguida das condições necessárias. Inserir link ou ação adicional somente quando existir continuação útil e disponível. | Toda pergunta abre uma resposta completa e nenhuma resposta contradiz a oferta ou o funcionamento implementado. |
| CMP-020 | `article_card_schema: object` | Definir título, categoria, resumo, metadados e mídia quando aplicável ao produto editorial. Resolver destaque e hierarquia conforme a importância editorial. Ausência intencional de imagem define uma variante textual explícita. | O card descreve o artigo correspondente; a página contém o conteúdo anunciado e toda mídia prevista está presente. |
| CMP-021 | `editorial_media_schema: object` | Relacionar imagem principal, legendas e imagens internas às ideias do conteúdo. Escolher recursos que tornem o assunto examinável ou compreensível. | As mídias acrescentam informação e as legendas identificam o detalhe relevante sem descrever o óbvio. |
| CMP-022 | `contact_block_schema: object` | Definir canal, disponibilidade real quando aplicável, responsável ou contexto e expectativa de retorno comprovada. Compor com imagem ou informação que ajude a iniciar o contato. | O bloco apresenta um caminho utilizável e as expectativas correspondem à operação real ou à demonstração identificada. |
| CMP-023 | `contact_field_selection: object[]` | Coletar somente campos que alterem atendimento, orçamento ou execução do pedido. Registrar finalidade e obrigatoriedade de cada campo no contrato. | Cada campo tem utilidade definida e o fluxo consegue ser concluído sem dados que não serão utilizados. |
| CMP-024 | `gallery_schema: object` | Definir ordem, grupos, proporções, legendas, visualização ampliada e navegação conforme o material. Permitir diferentes proporções quando fizerem parte da linguagem editorial. | A galeria apresenta ativos completos e qualquer ampliação ou navegação anunciada funciona nos dispositivos previstos. |
| CMP-025 | `product_demo_view: object` | Construir demonstração de interface com dados e estados suficientes para explicar o recurso principal. Escolher quais interações são reais, simuladas ou apenas ilustrativas. | O visitante entende o recurso apresentado e a interação entregue corresponde à classificação declarada. |
| CMP-026 | `chart_component_schema: object` | Definir pergunta respondida, conjunto de dados, escala, unidade, legenda e estados de ausência de dados. Escolher a forma visual pela relação representada. | O gráfico corresponde aos dados e não usa alturas, áreas ou tendências decorativas como números reais. |
| CMP-027 | `data_table_schema: object` | Definir colunas, tipos, unidades, ordenação, alinhamento e estratégia para conteúdo longo. Planejar a leitura no celular conforme a prioridade dos dados. | Valores podem ser comparados sem ambiguidade e nenhuma coluna essencial desaparece sem alternativa prevista. |
| CMP-028 | `navigation_content_map: tree` | Organizar rótulos e agrupamentos pelas tarefas do visitante. Vincular item, rota e estado ativo ao mesmo mapa de informação. | Todo item relevante tem destino existente e o visitante consegue reconhecer onde está. |
| CMP-029 | `footer_content_schema: object` | Selecionar navegação complementar, contato, identificação do negócio e documentos existentes conforme o projeto. Resolver newsletter somente quando houver fluxo correspondente. | O rodapé contém informações completas e nenhum link ou campo aparece apenas para preencher espaço. |
| CMP-030 | `card_content_balance: object` | Definir quais campos têm prioridade, quais podem variar de altura e quais ficam alinhados dentro de uma coleção. Usar a estrutura de conteúdo para decidir se alturas iguais ajudam. | Conteúdos completos cabem sem cortes arbitrários e o alinhamento não cria grandes áreas vazias sem função. |
| CMP-031 | `repeated_component_contract: object` | Compartilhar campos, estados e decisões visuais entre instâncias com função equivalente. Criar variantes explícitas quando conteúdo e função justificarem diferença. | Uma correção no componente não quebra outra instância e as variantes permanecem identificáveis no código e no contrato. |
| CMP-032 | `component_completeness: checklist` | Exigir conteúdo, mídia, estados, responsividade e comportamento aplicáveis antes de classificar um componente como pronto. Avaliar o bloco renderizado com seus dados finais. | A implementação entregue não depende de frases, arquivos ou operações que ainda precisam ser adicionados. |
| CMP-033 | `commerce_item_schema: object` | Quando houver venda de itens, definir nome, variações, mídia, preço, disponibilidade e ação conforme os dados do produto. Integrar a seleção à próxima etapa prevista. | Variação, preço e disponibilidade permanecem coerentes entre coleção, detalhe e ação; a interface não anuncia compra concluída sem confirmação correspondente. |
| CMP-034 | `booking_offer_schema: object` | Para agendamento, resolver serviço, duração quando conhecida, disponibilidade, fuso, informações exigidas e estados de confirmação. Distinguir solicitação de horário confirmado. | A pessoa entende o que está reservando e a mensagem final corresponde ao estado real ou demo da operação. |
| CMP-035 | `hero_content_assembly: object` | Compor identificação, mensagem, mídia, ação e contexto conforme a intenção da página. Determinar qual elemento domina e quais informações podem ser descobertas depois. | A primeira composição funciona com seu conteúdo final e estabelece uma hierarquia específica para o produto. |
| CMP-036 | `trust_indicator_schema: object` | Escolher selos, dados, credenciais ou condições que ajudem a avaliar a oferta. Associar cada indicador ao significado e à origem correspondentes. | O indicador pode ser explicado com evidência ou identificação demo e não aparece como ornamento que simula certificação. |

### Estrutura de dados exigida para entidades editoriais

```yaml
editorial_entity:
  id: string
  entity_type: testimonial | case | service | person | article | product | metric
  content_origin: real | demo | illustrative
  disclosure:
    required: boolean
    label: string
    placement: component | clearly_delimited_group
  content:
    title: string
    body: string
    metadata: object
  media:
    - asset_id: string
      file_path_or_resolved_url: string
      origin: real | demo | illustrative
      purpose: string
      focal_anchor: [number, number]
      variants: array
      load_verification:
        status: untested | passed | failed | not_applicable
        method: inspection | executed_test | null
        evidence: string_or_null
        reason: string_or_null
  source:
    kind: user_material | public_source | generated_demo | generated_illustration
    reference: string_or_null
  relations: object
  display_contract:
    component_id: string
    approved_content_version: string
    breakpoint_variants: object
  verification:
    text_complete:
      status: untested | passed | failed | not_applicable
      method: inspection | executed_test | null
      evidence: string_or_null
      reason: string_or_null
    required_media_present:
      status: untested | passed | failed | not_applicable
      method: inspection | executed_test | null
      evidence: string_or_null
      reason: string_or_null
    relationships_valid:
      status: untested | passed | failed | not_applicable
      method: inspection | executed_test | null
      evidence: string_or_null
      reason: string_or_null
    destinations_valid:
      status: untested | passed | failed | not_applicable
      method: inspection | executed_test | null
      evidence: string_or_null
      reason: string_or_null
    disclosure_preserved:
      status: untested | passed | failed | not_applicable
      method: inspection | executed_test | null
      evidence: string_or_null
      reason: string_or_null
```

`passed` exige método e evidência; `not_applicable` exige motivo. `untested` não equivale a falha nem a aprovação. Inferências orientam decisões, mas não recebem `passed` como teste executado. O bloco acima declara tipos e campos; a execução preenche os valores reais do projeto.

### Resolução conjunta obrigatória

1. Conteúdo define a informação necessária; composição define prioridade e distribuição; tipografia define as condições de leitura. Resolver divergências por alteração explícita do contrato, com o responsável de cada domínio.
2. A mídia deve ser produzida ou obtida antes de aprovar a seção que depende de seu enquadramento. Um bloco com área vazia não comprova a composição final.
3. Em conteúdo demonstrativo, preencher a entidade por inteiro e materializar seus arquivos. A identificação demo acompanha a composição pronta; não substitui nome, foto, relato, descrição ou dados exigidos.
4. Validar a página com textos e ativos finais. Strings curtas de teste não autorizam aprovar um layout que ainda não recebeu o conteúdo destinado ao usuário.
5. Entregar divergências como propriedades concretas: campo ausente, foto incompatível, linha excedente, corte inadequado, destino inexistente, dado incoerente ou origem não identificada. A correção modifica a propriedade e reapresenta o estado afetado.


---

## Execução de websites originais: responsividade, movimento, engenharia e validação

Este fragmento contém **144 parâmetros operacionais**: 36 de responsividade, 36 de movimento, 36 de engenharia e 36 de validação. A referência de qualidade é o **contrato de design original do próprio projeto**: sua intenção, conteúdo, composição, componentes, estados e comportamento aprovados. Screenshots documentam esse projeto e ajudam a detectar regressões depois da aprovação visual.

### Como resolver estes parâmetros

Cada agente deve devolver valor resolvido, unidade quando aplicável, componente ou rota afetada, justificativa ligada à tarefa do visitante e evidência do teste. `N/A` exige a condição concreta que torna o parâmetro inaplicável. Um site editorial estático não precisa receber autenticação ou banco de dados para preencher uma tabela. Um sistema com dados remotos precisa implementar os estados exigidos por esses dados. Cada campo pode depender de outro agente, mas deve ter um responsável final.

Os intervalos de duração, tamanhos de amostra e demais números identificados como **proposta interna** são pontos de partida deste método, ajustáveis ao projeto. Eles não são apresentados como padrões oficiais. As exigências normativas citadas explicitamente remetem às fontes primárias no final. Cumprir os itens citados isoladamente não equivale a certificar toda a conformidade com WCAG.

### RSP: responsividade concebida junto com a composição

| ID | Parâmetro/tipo | Regra de resolução/valor | Teste de aceitação |
|---|---|---|---|
| RSP-001 | Matriz de telas / lista de viewports | Selecionar larguras e alturas a partir das tarefas e superfícies previstas. Proposta interna inicial: 390×844, 768×1024 e 1440×900, acrescentando os casos que o projeto realmente usa. | Cada viewport declarado tem captura da página e registro do fluxo principal; nenhum é aprovado por extrapolação de outro. |
| RSP-002 | Modalidade de entrada / conjunto | Registrar por componente se recebe mouse, teclado, toque ou combinação. Resolver explicitamente hover, arrasto e menus para entradas que não possuem cursor. | O mesmo objetivo pode ser concluído nas modalidades aplicáveis, sem depender de hover em tela de toque. |
| RSP-003 | Breakpoint por conteúdo / px e motivo | Criar mudança de composição onde texto, navegação, mídia ou controles deixam de funcionar juntos. O breakpoint precisa descrever o conflito que resolve. | Redimensionamento contínuo mostra transição antes da colisão; não aparecem lacunas entre faixas de estilo. |
| RSP-004 | Contêiner e margens / comprimento | Definir largura máxima, largura fluida e margens laterais por tipo de seção. Permitir seções amplas ou sangradas quando isso cumprir a composição original. | Texto, mídia e elementos de fundo mantêm os alinhamentos contratados em cada largura, sem impor um único contêiner a tudo. |
| RSP-005 | Escala fluida / mínimo, função e máximo | Resolver tamanhos de títulos, espaçamentos e mídia com limites explícitos. O crescimento deve encerrar antes de prejudicar leitura, proporção ou ação principal. | Entre os extremos, nenhum tamanho salta sem motivo; nas pontas, títulos e controles continuam cabendo. |
| RSP-006 | Grade de cada seção / colunas e gaps | Escolher colunas por conteúdo e importância, definindo mínimos dos itens, espaçamentos e mudança de arranjo. Não aplicar uma grade universal às seções. | Cada seção mantém sua função visual; cards não ficam estreitos demais e linhas não ganham distribuição acidental. |
| RSP-007 | Ordem semântica / sequência de elementos | Escrever a sequência de leitura antes de posicionar visualmente. Reordenações devem preservar entendimento e percurso de teclado nas diferentes telas. | Leitura sem CSS e navegação por Tab seguem uma ordem compreensível, mesmo quando a composição desktop é assimétrica. |
| RSP-008 | Prioridade no celular / mapa de conteúdo | Determinar qual informação e qual ação precisam aparecer primeiro em cada seção. Reduzir elementos acessórios sem eliminar a resposta principal. | Em tela estreita, o visitante entende o bloco antes de encontrar controles ou conteúdo secundário. |
| RSP-009 | Quebra de títulos / regras por faixa | Resolver largura, tamanho, entrelinha e eventuais quebras editoriais com o texto final. Quebras manuais devem ser específicas de contexto, não correção universal. | O título real não apresenta palavra isolada indesejada, corte, colisão ou quebra que altera o sentido nos viewports definidos. |
| RSP-010 | Comprimento de leitura / largura em caracteres | Definir largura máxima dos parágrafos pela fonte e pelo conteúdo. Proposta interna de exploração: 45–80 caracteres por linha para texto corrido, com ajuste visual justificado. | Parágrafos longos permanecem fáceis de acompanhar; ampliar a tela não transforma o texto em uma linha excessivamente extensa. |
| RSP-011 | Ampliação de texto / comportamento | Manter leitura e funções com texto ampliado a 200%, considerando as exceções do SC 1.4.4. Evitar alturas fixas em caixas cujo conteúdo cresce. | A ampliação não corta mensagens, rótulos ou botões e não impede concluir o fluxo. Ver fonte W3C. |
| RSP-012 | Composição de formulários / agrupamento | Agrupar campos que pertencem à mesma decisão. Empilhar quando os rótulos ou entradas perderem espaço, preservando instruções, erros e relação entre campos. | Campos com dados longos, mensagens de erro e teclado virtual continuam legíveis e operáveis. |
| RSP-013 | Colapso da navegação / condição | Trocar a navegação quando seus itens realmente deixarem de caber com legibilidade e área de ação. Definir o comportamento do item ativo e de subníveis. | Nenhum item encosta, quebra indevidamente ou desaparece antes de o menu alternativo estar disponível. |
| RSP-014 | Altura do menu móvel / limite e rolagem | Fazer o menu caber na área visível; se houver conteúdo maior, permitir rolagem no próprio menu com fechamento acessível. Preservar o contexto de retorno. | Em tela baixa e com texto ampliado, todos os links e o fechamento podem ser alcançados. |
| RSP-015 | Direção de arte das imagens / variantes | Definir quando a tela estreita exige outro enquadramento ou arquivo, usando o assunto da imagem e sua função informativa como critério. | A imagem mobile conserva o detalhe que explica o conteúdo; nenhuma variante é apenas uma caixa preenchida sem assunto visível. |
| RSP-016 | Ponto focal / posição por faixa | Registrar o ponto ou área que deve permanecer visível em cada imagem recortada. Resolver `object-position` ou equivalente por contexto. | Rostos, produto, ação e detalhes necessários não são cortados em nenhum viewport contratado. |
| RSP-017 | Proporção de mídia / ratio e comportamento | Especificar proporção do contêiner, modo de encaixe e espaço reservado para imagens, vídeos e embeds. Permitir proporções diferentes quando fizerem parte da composição. | A mídia não distorce, não muda a altura abruptamente ao carregar e não oculta controles do player. |
| RSP-018 | Áreas seguras / inset | Considerar recortes físicos e barras do sistema em ações presas à tela, especialmente rodapés e controles laterais. Usar os insets disponíveis sem duplicar padding. | Elementos fixos continuam visíveis e acionáveis em dispositivo com área segura, em retrato e paisagem. |
| RSP-019 | Altura visível dinâmica / unidade e fallback | Escolher unidades de viewport e limites de altura que acompanhem barras móveis quando a seção depender da altura da tela. Preservar acesso ao conteúdo se a altura cair. | Abrir e recolher barras do navegador não esconde o CTA, não corta o menu e não provoca saltos que interrompem a tarefa. |
| RSP-020 | Ocupação por elementos fixos / mapa de camadas | Somar cabeçalho, CTA fixo, avisos e controles flutuantes antes de aprová-los. Definir quais recuam ou mudam de posição em telas pequenas. | A área útil continua suficiente para ler e preencher; elementos fixos não cobrem conteúdo focado ou ações concorrentes. |
| RSP-021 | Destino de âncoras / deslocamento | Resolver compensação do cabeçalho e identificação visual do destino. Âncoras devem permanecer válidas após expansão de conteúdo ou mudança de tela. | Cada link interno leva ao título correto, visível e sem ficar escondido por cabeçalho fixo. |
| RSP-022 | Teclado virtual / visibilidade do campo | Prever redução de altura e deslocamento da tela durante entrada de dados. Posicionar confirmação e erro junto ao campo sem bloquear a edição. | Ao abrir o teclado, o campo ativo, seu rótulo e o caminho de continuação permanecem alcançáveis. |
| RSP-023 | Área de toque / dimensões e separação | Resolver tamanho e espaço entre ações frequentes. Proposta interna: explorar área de ação de pelo menos 44×44 CSS px, mesmo com ícone menor; justificar exceções contextuais. | Toques nas bordas acionam o controle correto; alvos vizinhos não se sobrepõem. A proposta interna não é apresentada como regra universal. |
| RSP-024 | Equivalência de hover / comportamento | Toda informação necessária que apareça ao passar o mouse precisa de acesso por foco, toque ou conteúdo persistente, conforme o componente. | Sem mouse, o visitante encontra preços, descrições, opções e ações que estavam no hover. |
| RSP-025 | Conteúdo extremo / política de quebra | Definir quebra, truncamento explicado ou expansão para nomes longos, URLs, preços extensos e idiomas previstos. Não usar corte silencioso em informação decisiva. | Dados curtos e longos não deformam a grade; o conteúdo completo continua acessível quando houver truncamento. |
| RSP-026 | Ícone com texto / alinhamento | Resolver alinhamento vertical, tamanho mínimo do ícone e comportamento quando o rótulo ocupa várias linhas. O ícone não pode comprimir o texto essencial. | Rótulos longos mantêm alinhamento legível e ícones não se deformam nem invadem linhas adjacentes. |
| RSP-027 | Fronteiras de breakpoint / matriz de teste | Verificar a largura imediatamente anterior, a própria largura e a seguinte a cada breakpoint relevante, além dos viewports principais. | Não há estado intermediário com dois menus, nenhum menu, lacuna de estilo ou conteúdo fora da tela. |
| RSP-028 | Tela baixa / limite vertical | Testar composições que usam altura de viewport em telas com pouca altura. Priorizar acesso ao conteúdo em vez de manter uma pose visual impossível. | Hero, modal e menu não exigem rolagem inacessível para chegar ao fechamento ou à ação. |
| RSP-029 | Orientação / regra de recomposição | Definir o que muda entre retrato e paisagem quando a relação de aspecto afetar mídia, menus ou controles. Não bloquear orientação sem necessidade funcional. | Girar o dispositivo preserva o estado do usuário e apresenta a interface sem corte ou sobreposição. |
| RSP-030 | Dados tabulares / tratamento estreito | Escolher tabela rolável identificável, resumo, detalhes expansíveis ou outra apresentação que preserve relações entre dados. Não quebrar cabeçalhos e valores sem vínculo. | O usuário identifica a qual coluna cada valor pertence e acessa todas as informações em tela estreita. |
| RSP-031 | Trilhos horizontais / descoberta e navegação | Se houver carrossel ou lista horizontal, mostrar sua continuidade e oferecer navegação apropriada. Definir snap, passo, item final e preservação da rolagem vertical. | Primeiro e último item são alcançáveis por toque e teclado; o gesto não aprisiona o scroll da página. |
| RSP-032 | Densidade das listas / variante por contexto | Ajustar metadados, imagem e espaços para a tarefa da lista. Não reduzir tudo proporcionalmente nem remover o campo que permite escolher entre itens. | Os itens continuam distinguíveis e comparáveis em cada tela, com dados e ações prioritários preservados. |
| RSP-033 | Rodapé responsivo / hierarquia e expansão | Organizar grupos, contatos e informações obrigatórias pela função. Usar expansão somente se reduzir a carga visual sem esconder um caminho importante. | Todos os destinos do rodapé podem ser encontrados e acionados, sem colunas estreitas ou listas de links cortadas. |
| RSP-034 | Overlays / dimensão e limites | Resolver largura máxima, margens, altura útil, posição e rolagem de menus, popovers e diálogos. Ajustar o lado de abertura quando faltar espaço. | Abrir controles próximos às bordas não cria conteúdo inacessível; fechar devolve o usuário ao contexto anterior. |
| RSP-035 | Telas muito largas / limite de expansão | Definir quais elementos expandem e quais permanecem limitados. Usar o espaço adicional para composição, sem afastar conteúdo relacionado além da leitura confortável. | Em tela larga, parágrafos, botões e imagens mantêm relações visuais intencionais; o site não parece esticado. |
| RSP-036 | Integridade informativa / inventário por faixa | Marcar cada conteúdo como preservado, reordenado, resumido com acesso ao completo ou dispensável naquele contexto. Ocultar por falta de implementação reprova o item. | A comparação do inventário entre telas demonstra que informação e funções essenciais permanecem disponíveis. |

### MOT: movimento com função, estados completos e controle

| ID | Parâmetro/tipo | Regra de resolução/valor | Teste de aceitação |
|---|---|---|---|
| MOT-001 | Finalidade do movimento / enum e justificativa | Classificar cada animação como orientação, continuidade, feedback, explicação ou expressão da marca. Descrever o que o movimento ajuda o visitante a perceber. | Animações sem função identificável são removidas ou reformuladas; a função pode ser apontada no componente real. |
| MOT-002 | Grafo de estados / transições | Enumerar estado inicial, eventos, estados intermediários e estado final do componente antes de animar. Definir transições inválidas e interrupções. | Cada interação leva a um estado válido; cliques rápidos não deixam o componente entre duas posições. |
| MOT-003 | Duração por papel / milissegundos | Resolver durações por tipo de ação. Proposta interna de exploração: 120–220 ms para feedback pequeno e 200–400 ms para transição de painel, ajustando distância e contexto. | O controle responde imediatamente e a duração não atrasa a tarefa; números finais ficam registrados no contrato. |
| MOT-004 | Curva temporal / easing | Selecionar curva conforme entrada, saída, continuidade ou movimento constante. Evitar usar a mesma curva em todas as animações sem considerar a ação. | A entrada não para bruscamente, a saída não arrasta e loops constantes não aceleram na emenda, salvo intenção explícita. |
| MOT-005 | Amplitude / distância, escala ou rotação | Definir deslocamento e escala pela dimensão do elemento e pela composição. O efeito deve preservar a leitura e o ponto de interação. | O elemento permanece rastreável, não invade conteúdo vizinho nem foge do cursor quando o usuário tenta acioná-lo. |
| MOT-006 | Opacidade e legibilidade / intervalo | Usar opacidade para apoiar a transição sem transformar conteúdo disponível em texto ilegível. Resolver quando o elemento participa de foco e acessibilidade. | Elementos visualmente ocultos não recebem foco por acidente e o estado final apresenta contraste e opacidade corretos. |
| MOT-007 | Propriedades animadas / lista permitida | Escolher propriedades pelo resultado e pelo custo observado. Priorizar transformações e opacidade quando adequadas, sem transformar isso em proibição de outras técnicas. | A gravação de desempenho não revela trabalho excessivo de layout causado por animações recorrentes. |
| MOT-008 | Atraso inicial / milissegundos | Aplicar atraso somente para ordenar percepção. Texto e ação necessários à tarefa não aguardam um ritual de entrada para se tornarem utilizáveis. | A primeira ação pode ser iniciada assim que o conteúdo estiver pronto, mesmo com efeitos decorativos ainda ocorrendo. |
| MOT-009 | Sequência entre elementos / ordem e intervalo | Definir ordem, intervalo e duração total da sequência por grupo. Evitar sequências que crescem indefinidamente com a quantidade de itens. | Com a maior quantidade prevista, o último item aparece em tempo compatível com a leitura e pode ser acessado sem espera artificial. |
| MOT-010 | Disponibilidade durante animação / regra | Determinar quais ações são válidas enquanto a transição acontece. Bloqueios temporários precisam decorrer de mudança real de estado, não de preferência estética. | Clicar, focar ou navegar durante a animação produz resultado definido, sem perda de ação ou resposta duplicada. |
| MOT-011 | Gatilho / evento e condição | Especificar carregamento, interseção, clique, foco, alteração de dados ou progresso real como gatilho. Registrar limiar e dependências quando houver scroll. | A animação acontece no momento planejado e não dispara por outro evento incidental. |
| MOT-012 | Repetição / política | Declarar uma vez por sessão, uma vez por entrada, sempre ou repetição contínua. A escolha deve respeitar o uso frequente do componente. | Voltar, rolar novamente ou reabrir o painel executa exatamente a política definida. |
| MOT-013 | Interrupção / cancelamento ou continuidade | Determinar se uma ação inversa reverte do ponto atual, conclui primeiro ou cancela. Não reiniciar do início sem necessidade. | Abrir e fechar rapidamente não provoca salto, estado fantasma ou acúmulo de animações. |
| MOT-014 | Scroll reverso / comportamento | Resolver a reação ao retornar a uma seção e ao mudar rapidamente a direção de scroll. Evitar reaparições que dificultam reler conteúdo já visto. | A leitura permanece estável em scroll lento, rápido e reverso; nenhum bloco fica invisível depois de ser atravessado. |
| MOT-015 | Falha da camada de animação / fallback | O estado base deve expor conteúdo e controles essenciais se a biblioteca ou script de movimento falhar. Esconder tudo até um callback exige alternativa segura. | Desativar a camada de animação mantém página legível e caminhos essenciais disponíveis. |
| MOT-016 | Movimento reduzido / variante | Definir alternativa para movimento não essencial quando `prefers-reduced-motion` indicar redução: retirar deslocamento, simplificar ou tornar a transição instantânea. | A preferência do sistema elimina ou reduz movimento não essencial sem esconder conteúdo nem apagar feedback. Ver MDN. |
| MOT-017 | Alteração de preferência / atualização | Aplicar mudanças de preferência de movimento durante a sessão quando o ambiente as informar. Registrar como loops e transições em curso se ajustam. | Alterar a preferência interrompe ou simplifica efeitos conforme o contrato, sem exigir recarregar a página. |
| MOT-018 | Continuidade de loop / período e emenda | Definir ciclo completo, posicionamento inicial/final e repetição de elementos quando necessária. Cópias visuais não devem criar semântica ou foco duplicados. | Observar pelo menos duas emendas não revela salto, buraco, aceleração inesperada ou repetição acessível indevida. |
| MOT-019 | Controle de movimento automático / ação persistente | Para movimento automático paralelo a outro conteúdo que dure mais de cinco segundos, oferecer pausa, parada ou ocultação, salvo exceção essencial aplicável; tratar autoatualização conforme SC 2.2.2. | O usuário pausa e continua usando a página; a pausa não depende de manter hover ou foco preso. Ver W3C. |
| MOT-020 | Visibilidade e execução / política | Suspender efeitos contínuos fora da tela ou em aba oculta quando não precisarem manter atividade real. Definir retomada sem salto prejudicial. | Fora de vista, o efeito não mantém trabalho evitável; voltar não produz falha visual ou conteúdo desatualizado indevido. |
| MOT-021 | Atualização por frame / agendamento | Sincronizar efeitos com o ciclo de renderização adequado e evitar leituras e escritas de layout alternadas repetidamente. Usar recursos nativos quando suficientes. | Perfil de execução do efeito mais pesado não mostra ciclos de medição e mutação desnecessários por item. |
| MOT-022 | Hover e foco / variantes equivalentes | Resolver feedback visual para hover e foco sem exigir que sejam idênticos. Foco precisa continuar identificável quando o mouse sai. | O usuário de teclado reconhece o controle ativo e acessa qualquer conteúdo que a interação revelar. |
| MOT-023 | Pressão e ativação / estado imediato | Definir feedback de pressionamento separado do resultado assíncrono. Preservar a área clicável mesmo se o conteúdo visual reduzir ou mover ligeiramente. | Mouse, toque e teclado recebem resposta perceptível e nenhuma animação cancela a ativação pretendida. |
| MOT-024 | Feedback assíncrono / estados visuais | Relacionar movimento a início, andamento, sucesso ou erro reais. Não transformar uma animação de conclusão em confirmação de operação ainda pendente. | Sucesso aparece somente após a confirmação apropriada; erro interrompe a indicação de andamento e permite recuperação. |
| MOT-025 | Entrada e saída de painéis / sequência | Definir ordem de backdrop, painel, conteúdo e liberação de scroll. A remoção do DOM ou equivalente deve acompanhar o estado real. | Fechar não deixa backdrop invisível bloqueando cliques nem libera scroll antes de concluir a transição contratada. |
| MOT-026 | Foco durante transições / destino | Definir quando o foco entra em diálogo ou menu e a qual acionador retorna. Elementos em saída não devem reter foco sem propósito. | Abrir, navegar e fechar por teclado termina com foco visível em elemento útil. |
| MOT-027 | Carrossel automático / prioridade do usuário | Se houver avanço automático, definir como interação, pausa e seleção manual afetam o ciclo. Informações importantes devem poder ser lidas sem corrida contra o tempo. | Selecionar um item não é desfeito imediatamente pelo temporizador; controles continuam operáveis e posição atual é identificável. |
| MOT-028 | Arrasto / limiar e limites | Definir área de início, direção, limiar e cancelamento do arrasto. Oferecer alternativa acionável para a mesma tarefa quando aplicável. | Pequenos movimentos não viram arrasto involuntário; rolagem vertical e navegação por botões continuam disponíveis. |
| MOT-029 | Cursor decorativo / escopo | Se fizer parte do conceito, limitar o cursor personalizado a superfícies adequadas e preservar indicação de links, texto e redimensionamento. Desativar em toque. | O cursor não encobre conteúdo, não cria atraso que prejudique apontar e não substitui estados necessários do sistema. |
| MOT-030 | Parallax ou profundidade / área e amplitude | Usar somente quando contribuir para a direção visual ou explicação. Definir amplitude, referência de movimento, limites e alternativa reduzida. | O conteúdo permanece legível, áreas clicáveis acompanham a posição visível e o efeito não é necessário para entender a página. |
| MOT-031 | Contadores e números animados / fonte e precisão | Animar exclusivamente valores definidos pelo conteúdo ou dados reais do projeto. Preservar unidade, separador, precisão e valor final acessível. | O número final coincide com a fonte; recarregar ou entrar novamente não inventa resultados ou altera a informação. |
| MOT-032 | Vídeo e áudio / disparo e alternativa | Definir poster existente, controles, som, repetição e resposta a autoplay bloqueado. Áudio não deve surgir como surpresa decorativa. | Com autoplay bloqueado ou mídia indisponível, o visitante ainda entende o bloco e consegue iniciar a reprodução quando aplicável. |
| MOT-033 | Indicador de progresso / determinado ou indeterminado | Exibir porcentagem somente quando derivada de progresso mensurável. Se houver apenas espera, usar indicação indeterminada com descrição da operação. | O progresso não chega a 100% antes da conclusão nem oferece precisão que a operação não fornece. |
| MOT-034 | Mudança de layout animada / preservação de contexto | Ao expandir, filtrar ou inserir conteúdo, manter a relação entre origem e resultado. Definir se a posição de leitura precisa ser preservada. | O usuário localiza a mudança sem perder o item que estava acompanhando; conteúdo não salta para fora de vista sem aviso. |
| MOT-035 | Verificação temporal / roteiro | Testar início, momento intermediário útil e conclusão, além das interrupções previstas. Captura estática não aprova por si só uma animação. | Existe observação ou gravação do comportamento completo, com todos os estados finais corretos. |
| MOT-036 | Encerramento de recursos / limpeza | Remover observadores, listeners, timers e animações quando o componente deixa de existir ou a rota muda. Respeitar retomada legítima quando voltar. | Repetir abertura, fechamento e navegação não multiplica callbacks, loops, eventos ou consumo evitável. |

### ENG: implementação funcional sem impor uma stack

| ID | Parâmetro/tipo | Regra de resolução/valor | Teste de aceitação |
|---|---|---|---|
| ENG-001 | Escolha de runtime / decisão arquitetural | Usar as capacidades existentes e a menor estrutura que suporte as funções contratadas. Justificar dependências pela tarefa, integração ou manutenção que resolvem. | O projeto executa no ambiente de entrega e não depende de tecnologia adicionada apenas para satisfazer preferência do agente. |
| ENG-002 | Fronteiras de módulos / mapa | Separar apresentação, conteúdo, estado e integrações onde isso reduz acoplamento real. Agrupar por responsabilidade e domínio; evitar arquivo monolítico e fragmentação sem função. | Alterar conteúdo, comportamento de um componente ou integração específica não exige editar regiões não relacionadas. |
| ENG-003 | Fonte dos tokens / contrato compartilhado | Centralizar cores, tipografia, espaçamentos e movimento aprovados, permitindo exceções nomeadas da composição. Tokens devem ter uso e proprietário identificáveis. | Mudar um token afeta os componentes esperados; valores concorrentes não recriam silenciosamente a mesma decisão. |
| ENG-004 | Sistema de componentes / família e variantes | Criar componentes a partir de padrões reais do projeto. Preservar diferenças entre seções que têm funções distintas; não encaixar todo conteúdo em um card genérico. | As variantes cobrem os casos reais sem condicionais incompreensíveis ou perda das composições aprovadas. |
| ENG-005 | Mapa de rotas / tabela de destinos | Registrar caminho, objetivo, layout, conteúdo e condições de acesso de cada rota existente. Diferenciar páginas, âncoras, downloads e destinos externos. | Todo destino previsto tem implementação ou destino externo válido e corresponde ao rótulo apresentado. |
| ENG-006 | Integridade dos links / URL ou ação | Resolver cada CTA e link com destino real ou ação funcional. `#`, clique vazio e URL inventada não representam implementação concluída. | Acionar cada link entrega a página, seção, arquivo ou ação prometida; destinos pendentes ficam identificados como pendências. |
| ENG-007 | Acesso direto / comportamento de rota | Suportar entrada e recarregamento em URLs internas no ambiente final. Tratar caminho inválido com resposta útil e código adequado quando controlável. | Abrir a rota em nova aba e recarregar funciona sem depender de navegação anterior pela home. |
| ENG-008 | Histórico de navegação / estado e scroll | Definir o que voltar e avançar preservam: filtros, item selecionado, posição de leitura e formulários quando aplicável. Respeitar o comportamento esperado do navegador. | Voltar retorna ao contexto útil sem perder estado relevante ou criar ciclos artificiais no histórico. |
| ENG-009 | Modelo de conteúdo e dados / esquema | Definir campos, tipos, opcionais, formatos, identificadores e relações antes de renderizar listas e detalhes. O componente deve responder a ausência legítima de campo. | Dados válidos passam; faltas previstas recebem tratamento definido; dados inválidos não quebram a página inteira. |
| ENG-010 | Dados de demonstração / fixtures completas | Preencher a experiência demonstrativa com textos, imagens existentes e situações coerentes. Identificar o caráter demo onde necessário; não usar alegações fictícias como prova real. | Cards, depoimentos demonstrativos, produtos e detalhes possuem todos os campos visuais previstos, sem `TODO`, caixa vazia ou imagem inexistente. |
| ENG-011 | Origem do estado / real, demo ou local | Declarar a origem de cada informação e operação. Uma simulação local pode demonstrar o fluxo, mas sua confirmação deve indicar o resultado que realmente ocorreu. | O sistema não informa envio, reserva, pagamento ou persistência externa se executou somente uma simulação local. |
| ENG-012 | Cardinalidade / zero, um e muitos | Definir comportamento de listas e grades com nenhum, um, quantidade típica e quantidade máxima prevista de itens. Escolher paginação ou carregamento incremental se necessário. | A composição não quebra com um item e não fica inutilizável com muitos; o estado sem dados tem ação útil quando cabível. |
| ENG-013 | Estado de carregamento / apresentação | Diferenciar primeira carga, atualização parcial e envio. Reservar espaço quando adequado e informar a operação sem apagar conteúdo útil já disponível. | Rede lenta mostra espera compreensível, mantém geometria controlada e não permite ações incompatíveis com o estado. |
| ENG-014 | Estado de erro / recuperação | Classificar falhas relevantes e apresentar mensagem concreta, contexto preservado e próxima ação possível. Evitar despejar detalhes internos para o visitante. | A falha pode ser reproduzida e o usuário consegue tentar novamente, corrigir dados ou seguir outro caminho pertinente. |
| ENG-015 | Estado vazio / motivo e ação | Distinguir ausência inicial, busca sem resultado, filtros restritivos e falta de acesso quando aplicável. Mostrar a explicação correta para cada caso. | O visitante entende por que não há itens e consegue criar, limpar filtros ou mudar a consulta conforme a situação. |
| ENG-016 | Estado de sucesso / confirmação | Mostrar o que foi concluído, com identificação ou próximo passo quando útil. Só usar confirmação após o evento que o contrato define como sucesso. | A confirmação corresponde ao estado real e o usuário sabe o que acontece depois sem adivinhar. |
| ENG-017 | Disponibilidade parcial / degradação | Isolar a falha de conteúdo secundário ou integração quando o restante da página ainda puder funcionar. Definir alternativas para offline ou serviço indisponível, quando relevantes. | Um recurso secundário indisponível não derruba conteúdo e navegação independentes; limitações ficam compreensíveis. |
| ENG-018 | Concorrência de respostas / regra | Evitar que uma resposta antiga substitua uma consulta ou escolha mais recente. Definir cancelamento, sequência ou descarte conforme a operação. | Alterar filtros rapidamente produz o resultado da seleção atual, mesmo quando as respostas chegam fora de ordem. |
| ENG-019 | Definição de campos / semântica e ajuda | Especificar rótulo, tipo, obrigatoriedade, formato, autocomplete e instrução necessária por campo. Coletar apenas dados ligados à função do formulário. | Rótulos permanecem visíveis durante o preenchimento; teclado e autocomplete correspondem ao dado pedido. |
| ENG-020 | Validação / momento e mensagem | Resolver validação no cliente e no servidor conforme o fluxo. Mostrar erros junto ao campo e preservar entradas válidas; informar regras antes quando necessário. | Valores inválidos geram orientação acionável e valores válidos não são descartados ao corrigir outro campo. |
| ENG-021 | Envio repetido / política | Bloquear duplicação involuntária durante envio e usar idempotência no serviço quando a operação exigir. Reabilitar a ação após falha recuperável. | Duplo clique ou repetição por rede lenta não cria duas operações indevidas nem deixa o botão bloqueado para sempre. |
| ENG-022 | Persistência / escopo e expiração | Definir o que vive apenas no componente, URL, sessão, dispositivo ou servidor, com duração adequada. Persistência sensível precisa seguir a arquitetura autorizada do projeto. | Recarregar, abrir outra aba e encerrar a sessão produzem os comportamentos previstos, sem prometer retenção inexistente. |
| ENG-023 | Busca, filtros e ordenação / contrato | Registrar combinação de filtros, regra de busca, ordenação, limpeza e representação na URL quando útil. Preservar escolhas ao abrir um detalhe e retornar. | Resultados correspondem aos critérios exibidos; limpar restaura o estado definido e o contador acompanha a lista. |
| ENG-024 | Manifesto de assets / inventário | Relacionar cada imagem, ícone, fonte e mídia ao arquivo ou URL existente, finalidade, dimensões e alternativa. Não registrar caminho especulativo como asset concluído. | Todos os arquivos referenciados carregam no ambiente final e correspondem ao conteúdo visível planejado. |
| ENG-025 | Carregamento de fontes / arquivos e fallback | Declarar pesos e estilos realmente disponíveis, formato, estratégia de exibição e família alternativa. Verificar caracteres usados no idioma do site. | Sem a fonte personalizada, o texto continua legível; com ela, pesos e caracteres corretos carregam sem síntese involuntária evidente. |
| ENG-026 | Entrega de imagens / variante e prioridade | Entregar dimensões adequadas ao espaço e densidade previstos, reservar área e definir prioridade segundo a visibilidade. Carregamento tardio não deve atrasar a mídia principal. | Imagens aparecem nítidas no tamanho usado, sem arquivo desnecessariamente grande ou deslocamento evitável de layout. |
| ENG-027 | Mídia temporal / poster, controles e alternativas | Incluir arquivos existentes, poster apropriado, controles e recursos de acesso necessários ao conteúdo. Tratar indisponibilidade sem deixar quadro vazio inexplicado. | A mídia funciona quando permitida e sua mensagem principal não depende de reprodução automática bem-sucedida. |
| ENG-028 | Estrutura semântica / elementos nativos | Usar links para navegação, botões para ações e estrutura de títulos e landmarks coerente. Preferir comportamento nativo quando resolve a função. | Teclado, tecnologia assistiva e menu contextual reconhecem corretamente ações e destinos. |
| ENG-029 | Metadados de página / campos por rota | Definir título, descrição, idioma, URL canônica quando aplicável e imagem de compartilhamento existente. Conteúdo indexável segue a intenção de cada rota. | A rota apresenta metadados próprios, sem texto de template ou imagem quebrada no compartilhamento. |
| ENG-030 | Contrato de integração / entrada, saída e falhas | Para cada serviço realmente necessário, documentar endpoint ou adaptador, payload, resposta, autenticação e casos de erro. Separar fixtures de chamadas reais. | Um teste controlado valida o contrato e o frontend trata respostas previstas sem depender de campos imaginados. |
| ENG-031 | Limite entre cliente e servidor / responsabilidade | Manter segredos e decisões privilegiadas no lado apropriado. A interface pode antecipar validação, mas não substitui controle de acesso ou cálculo autoritativo quando necessário. | Bundle e respostas públicas não expõem segredos; operações protegidas não dependem apenas de esconder botões. |
| ENG-032 | Conteúdo externo / renderização segura | Renderizar textos como texto por padrão. Se HTML externo for requisito, usar tratamento apropriado à fonte e aos recursos permitidos. | Entrada contendo marcação inesperada não executa código nem rompe a estrutura do documento. |
| ENG-033 | Ciclo de requisição / cancelamento e timeout | Definir encerramento ao trocar de rota ou abandonar uma consulta, tempo de espera útil e comportamento de nova tentativa. Não multiplicar chamadas por renderização. | Navegar rapidamente não gera atualização em componente encerrado, spam de requisições ou espera sem saída. |
| ENG-034 | Cache e atualização / política | Definir quais dados podem ser reaproveitados, por quanto tempo e quais ações invalidam o cache. Diferenciar conteúdo estável de estado operacional recente. | Após uma alteração bem-sucedida, a interface mostra o estado coerente; voltar não restaura silenciosamente dados já invalidados. |
| ENG-035 | Orçamento de desempenho / limites por rota | Definir orçamento interno de bytes, trabalho de scripts e tempo para tarefas relevantes conforme dispositivo e rede alvo. Medir antes de escolher o que reduzir. | A rota atende ao orçamento documentado no ambiente de teste; métricas de laboratório não são apresentadas como dados reais de usuários. |
| ENG-036 | Execução e entrega / procedimento reproduzível | Documentar instalação, execução, build e configuração necessária sem incluir segredos. Separar código final, assets e dados de teste de arquivos temporários. | Outra execução do procedimento produz a versão entregue, com rotas, imagens e funções disponíveis no ambiente previsto. |

### VAL: aceitação do projeto original e evidência de funcionamento

| ID | Parâmetro/tipo | Regra de resolução/valor | Teste de aceitação |
|---|---|---|---|
| VAL-001 | Contrato de aceitação / versão | Identificar a versão do design original, conteúdos, rotas e estados que serão avaliados. Mudanças aprovadas atualizam o contrato com motivo e impacto. | A equipe sabe qual decisão é vigente; nenhum agente corrige uma divergência alterando sozinho o alvo de aprovação. |
| VAL-002 | Ambiente da evidência / registro | Registrar navegador, versão, viewport, escala, preferências, conteúdo de teste e estado capturado. Repetir condições ao investigar regressões visuais. | Duas capturas comparáveis possuem condições registradas; diferenças de ambiente não são confundidas com defeitos do projeto. |
| VAL-003 | Build e execução / gate | Executar o procedimento real de build e abrir a saída servida no ambiente de entrega ou equivalente. Compilação sozinha não valida experiência visual. | O build conclui e a versão produzida abre com conteúdo, estilos, mídia e rotas presentes. |
| VAL-004 | Cobertura de seções / inventário | Enumerar todas as seções e componentes relevantes de cada rota. Atribuir responsável e resultado de inspeção a cada um. | Nenhuma seção fica sem revisão porque estava abaixo da primeira dobra ou dentro de expansão. |
| VAL-005 | Inspeção visual integral / capturas | Capturar visão completa para ritmo geral e trechos em escala legível para detalhes. Inspecionar cabeçalho, transições entre seções e rodapé. | Cada seção apresenta conteúdo final e composição resolvida; a aprovação não se baseia apenas no hero. |
| VAL-006 | Cobertura de estados / matriz | Listar estados normais, foco, seleção, abertura, carregamento, erro, vazio e sucesso quando aplicáveis. Priorizar os que alteram layout ou tarefa. | Todos os estados aplicáveis têm forma de reprodução e resultado registrado. |
| VAL-007 | Veracidade da validação / evidência | Distinguir executado, inspecionado, inferido e não verificado. Guardar evidência proporcional ao risco, sem inventar resultados de ferramentas ou dispositivos. | O relatório identifica exatamente o que foi observado e o que permanece pendente. |
| VAL-008 | Integridade dos assets / gate | Verificar carregamento, arquivo correto, dimensões e renderização de cada asset publicado. Um HTTP 200 que entrega HTML não aprova uma imagem. | Imagens e fontes decodificam; ícones não viram caracteres ausentes; não existem espaços vazios causados por arquivos faltantes. |
| VAL-009 | Fonte real e fallback / teste de falha | Conferir os arquivos usados e testar indisponibilidade da fonte personalizada. Esperar o layout das fontes usadas estabilizar antes da captura principal. | A tipografia final corresponde à decisão do projeto e o fallback preserva leitura, botões e campos sem cortes. Ver MDN. |
| VAL-010 | Conteúdo completo / gate | Procurar textos provisórios, campos vazios indevidos, botões sem rótulo, legendas faltantes e blocos sem resposta. Dados demo devem ser completos e coerentes. | Nenhum placeholder involuntário ou conteúdo indispensável ausente permanece na versão aprovada. |
| VAL-011 | Demonstração identificada / consistência | Conferir a marcação de conteúdo demo em cards, detalhes e confirmações relacionadas. O visual deve estar completo sem transformar ficção em evidência comercial. | O visitante reconhece a demonstração onde isso muda a interpretação; não há depoimento inventado apresentado como cliente real. |
| VAL-012 | Destinos e rotas / gate | Percorrer navegação, CTAs, rodapé, âncoras, downloads e rotas diretas. Validar também página inexistente e retorno ao caminho útil. | Nenhum caminho essencial termina em clique vazio, arquivo faltante, rota quebrada ou destino diferente do prometido. |
| VAL-013 | Formulário completo / roteiro | Preencher caso válido, campos obrigatórios ausentes, valor inválido, correção, envio e resultado. Usar dados de teste e ambiente apropriado. | O fluxo confirma o resultado real, preserva dados úteis e permite corrigir falhas sem reiniciar desnecessariamente. |
| VAL-014 | Falhas controladas / injeção | Simular lentidão, resposta vazia, erro de serviço e interrupção nos pontos que dependem de dados. Não esperar o erro acontecer em produção para desenhá-lo. | Cada falha prevista produz mensagem, estado e recuperação definidos, sem travar a página inteira. |
| VAL-015 | Protocolos de contato e ações externas / destino | Conferir telefone, e-mail, mensageria, agenda ou checkout configurados, inclusive parâmetros e texto do CTA. A verificação não exige concluir uma transação real. | O link abre o destino correto com dados coerentes; o relatório não afirma envio ou compra que não ocorreu. |
| VAL-016 | Percurso por teclado / roteiro | Executar a tarefa principal com teclado, seguindo ordem de foco e comandos compatíveis com o componente. Verificar possibilidade de sair de cada região. | Não existe armadilha de foco e todos os controles necessários podem ser alcançados e acionados. |
| VAL-017 | Foco e diálogos / inspeção | Conferir indicador de foco, abertura, navegação interna, fechamento e retorno ao acionador. Verificar obstrução por elementos fixos. | O usuário sempre consegue localizar o foco e continuar a tarefa depois de fechar o diálogo. |
| VAL-018 | Toque e gestos / roteiro | Testar alvos próximos, arrasto, rolagem, menu e componentes horizontais na modalidade de toque. Conferir alternativas para gestos complexos aplicáveis. | A tarefa pode ser concluída sem hover e sem prender a rolagem da página em uma área interativa. |
| VAL-019 | Contraste textual / razão | Aplicar o SC 1.4.3: ao menos 4,5:1 para texto comum e 3:1 para texto grande, considerando definição e exceções da norma. Avaliar fundos efetivos. | Todas as combinações relevantes passam, inclusive texto sobre mídia e estados de foco ou hover. Ver W3C. |
| VAL-020 | Contraste funcional não textual / razão | Aplicar o SC 1.4.11 às informações visuais necessárias para identificar controles, estados e gráficos relevantes: ao menos 3:1 contra cores adjacentes, com exceções aplicáveis. | Controles e indicadores necessários continuam distinguíveis sem depender de borda ou ícone de contraste insuficiente. Ver W3C. |
| VAL-021 | Reflow e overflow / gate | Verificar reflow do conteúdo vertical na largura equivalente a 320 CSS px, considerando as exceções do SC 1.4.10. Identificar a causa de overflow antes de ocultá-lo. | Não há perda de conteúdo ou rolagem em duas dimensões fora das exceções; `overflow:hidden` não mascara texto ou controles cortados. Ver W3C. |
| VAL-022 | Preferência de movimento / variante | Ativar redução de movimento e percorrer os mesmos caminhos. Avaliar se o efeito foi realmente reduzido e se sua informação continua presente. | Não restam movimentos não essenciais sem tratamento, nem elementos invisíveis porque a animação foi removida. |
| VAL-023 | Loops e atualizações automáticas / gate | Observar ciclos completos, emendas, pausa, retomada e saída da tela. Testar o controle persistente quando exigido pelo comportamento. | O loop não salta, não duplica foco ou semântica e pode ser controlado conforme o contrato e os critérios aplicáveis. |
| VAL-024 | Compatibilidade / matriz de navegadores | Selecionar navegadores e dispositivos conforme o público e os recursos utilizados. Testar especialmente os recursos cuja compatibilidade muda a tarefa. | Cada ambiente contratado passa no fluxo principal; diferenças restantes têm impacto e tratamento documentados. |
| VAL-025 | Condições de carregamento / matriz | Verificar primeira visita, retorno com cache, rede lenta e asset indisponível nos componentes relevantes. Aguardar condições reais de prontidão. | A experiência mantém feedback, acesso ao conteúdo possível e resultado coerente em todas as condições previstas. |
| VAL-026 | Console e rede / inspeção | Investigar erros, chamadas repetidas, recursos ausentes e avisos relacionados à execução. Diferenciar problema próprio de ruído externo sem ignorar impacto. | Nenhum erro próprio não tratado compromete conteúdo, interação ou integração contratada. |
| VAL-027 | Desempenho medido / evidência | Medir rotas e tarefas representativas no ambiente definido e comparar com o orçamento interno. Registrar dispositivo, rede e método junto aos resultados. | Os limites contratados passam; qualquer desvio é específico e não é escondido por uma nota agregada de ferramenta. |
| VAL-028 | Regressão visual / baseline do próprio projeto | Depois da aprovação da composição original, salvar capturas de estados estáveis para mudanças futuras. Atualizar baseline somente quando a mudança de design for intencional e revisada. | Uma regressão real gera revisão; a captura nova não substitui automaticamente a aprovada para fazer o teste passar. Ver Playwright. |
| VAL-029 | Estabilização da captura / condição | Aguardar fontes, imagens e estado de interface definidos; posicionar cursor e scroll de modo explícito. Tratar movimento contínuo de forma reproduzível. | Capturas repetidas do mesmo estado são comparáveis; o teste temporal continua separado do screenshot estático. |
| VAL-030 | Sobreposição e clipping / inspeção geométrica | Conferir máscaras, camadas, z-index, sticky, popovers e limites dos contêineres. Testar textos longos e mensagens que aumentam a altura. | Nenhuma informação ou controle necessário fica atrás de outra camada, cortado ou visível sem poder ser acionado. |
| VAL-031 | Hierarquia e relação entre seções / revisão visual | Ler títulos, mídia e ações na ordem real do projeto. Conferir se as decisões de escala, contraste e espaçamento destacam a informação prevista no contrato. | O revisor percorre os cenários definidos, localiza conteúdos e ações necessários e registra divergências entre a hierarquia implementada e o contrato. Essa revisão avalia o projeto; afirmações sobre compreensão de visitantes exigem observação de participantes reais. |
| VAL-032 | Precisão do conteúdo / revisão cruzada | Conferir preços, unidades, nomes, contatos, números e condições contra o conteúdo aprovado. Distinguir fato, ilustração e demonstração em todos os contextos. | Não há contradição entre home, detalhes, CTA e confirmação; dados inventados não assumem aparência de prova verificada. |
| VAL-033 | Relatório por falha / registro acionável | Para cada problema, registrar rota, estado, viewport, esperado, observado, evidência, gravidade e responsável. Evitar avaliações vagas como “melhorar o mobile”. | Outro agente consegue reproduzir o problema e verificar a correção usando o registro. |
| VAL-034 | Gravidade e gates / classificação | Tratar conteúdo essencial ausente, caminho quebrado, asset indispensável faltante e tarefa impossível como bloqueios. Não compensar bloqueio com média alta em outros itens. | A versão não recebe status de concluída enquanto existir bloqueio; pendências menores têm decisão explícita. |
| VAL-035 | Verificação após alteração / escopo de impacto | Revalidar o componente alterado, os estados atingidos e os usos compartilhados. Ampliar o teste somente quando a mudança puder afetar outras rotas ou tokens. | A correção resolve o defeito sem regressão nos consumidores relevantes; não há bateria repetida sem risco concreto a resolver. |
| VAL-036 | Encerramento / critérios cumulativos | Concluir quando inventário, conteúdo, assets, rotas, estados, responsividade, inspeção visual e tarefas contratadas estiverem aprovados, com limitações restantes registradas. | A entrega é utilizável e verificável; não recebe “100% pronto” baseada apenas em build, screenshot do topo ou opinião do agente. |

### Fontes primárias e limites de interpretação

Os documentos abaixo sustentam apenas os comportamentos de plataforma e critérios normativos explicitamente referenciados. Os demais parâmetros descrevem decisões de projeto e verificações propostas por este método, não uma norma externa.

- **W3C, WCAG 2.2, recomendação normativa:** https://www.w3.org/TR/WCAG22/ . Critérios citados: 1.4.3, 1.4.4, 1.4.10, 1.4.11 e 2.2.2. A aplicação completa exige considerar definições, exceções e escopo de conformidade.
- **W3C, explicação do contraste textual:** https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html . Texto grande usa a definição da norma; não basta chamá-lo de título. Razões mínimas não devem ser aprovadas por arredondamento.
- **W3C, explicação do contraste não textual:** https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html . O requisito alcança informação visual necessária; não exige borda decorativa em todos os botões.
- **W3C, explicação de reflow:** https://www.w3.org/WAI/WCAG22/Understanding/reflow.html . Existem exceções para partes cujo uso ou significado exige disposição bidimensional, como tabelas e mapas.
- **W3C, explicação de pausa, parada e ocultação:** https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html . A regra de mais de cinco segundos para movimento não deve ser aplicada indevidamente como isenção geral para informação autoatualizada.
- **MDN, preferência de movimento reduzido:** https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion . A preferência informa que movimento não essencial deve ser reduzido, removido ou substituído conforme a experiência.
- **MDN, carregamento de fontes:** https://developer.mozilla.org/en-US/docs/Web/API/Document/fonts . `document.fonts.ready` aguarda fontes usadas e operações de layout; sozinho, não demonstra que toda fonte declarada foi utilizada.
- **Playwright, comparações visuais:** https://playwright.dev/docs/test-snapshots . Renderização varia com ambiente; preservar as condições é necessário para comparar regressões do próprio projeto.
- **Playwright, captura e animações:** https://playwright.dev/docs/api/class-pageassertions#page-assertions-to-have-screenshot-1 . Desativar animações para screenshot não valida o comportamento temporal: animações finitas podem avançar ao final e infinitas retornar ao início durante a captura.


---

## CONTRATOS DE SAÍDA, CORREÇÃO E ENTREGA

### Contrato de saída de cada agente

| Saída | Conteúdo obrigatório | Reprovação |
| --- | --- | --- |
| Decisões do domínio | IDs ativados, valores escolhidos, unidades, contexto, dependências e versão. | Lista de adjetivos, preferências sem consequência ou valores ainda não resolvidos apresentados como finais. |
| Materiais produzidos | Textos completos, arquivos, componentes ou estados que pertencem ao domínio. | Promessa de produzir depois, arquivo inexistente ou componente sem dados. |
| Interface com os outros agentes | Entradas consumidas e alterações que obrigam revalidação. | Mudança silenciosa de fonte, conteúdo, proporção, mídia ou comportamento pertencente a outro papel. |
| Evidência de execução | Captura, teste ou inspeção compatível com o que foi feito. | Alegar teste que não ocorreu ou tratar texto de intenção como prova visual. |
| Pendências reais | Elemento afetado, motivo concreto e efeito no escopo. | Encerrar com “ajustes finais” sem identificar o que falta. |

### Anatomia de uma tarefa delegada

```yaml
delegation_contract:
  role: nome_do_papel
  objective: resultado_concreto_que_este_agente_precisa_produzir
  project_revision: versao_atual_do_contrato
  parameter_ids: lista_dos_parametros_ativos
  input_artifacts: arquivos_ou_dados_realmente_disponiveis
  dependencies: decisoes_anteriores_que_devem_ser_respeitadas
  allowed_decisions: campos_sob_responsabilidade_deste_papel
  output_artifacts: materiais_que_o_papel_precisa_entregar
  required_states: estados_e_larguras_que_afetam_o_resultado
  acceptance: verificacoes_observaveis
  integration_notes: dependencias_que_precisam_ser_revalidadas
```

Esse bloco é um schema declarativo. Na execução, substituir as descrições por dados do projeto. Não colocar esse texto no conteúdo público do website.

### Formato de uma decisão resolvida

O valor pode ser string, número, objeto ou lista conforme o parâmetro. A unidade deve estar explícita quando houver medida. Decisões compostas podem apontar para um arquivo do projeto em vez de duplicar seu conteúdo.

```yaml
resolved_parameter:
  catalog_id: ID_DO_CATALOGO
  decision_id: instancia_unica_desta_decisao_no_projeto
  applies: true
  owner: papel_responsavel
  depends_on:
    - decision_id: identidade_da_dependencia_quando_existir
      revision: versao_consumida
  value:
    type: tipo_do_valor
    data: valor_concreto_escolhido
    unit: unidade_ou_nao_aplicavel
  status: decided
  origin: project_decision
  scope:
    pages: []
    components: []
    viewport_ranges: []
    states: []
  decision_note: justificativa_curta_da_escolha
  acceptance: []
  evidence: []
  revision: 1
  verified_against:
    self_revision: versao_verificada_ou_nulo
    dependencies: []
```

### Gates de qualidade da criação original

Os gates são critérios internos de execução. Uma aprovação é sustentada por resultado observado. O catálogo não promete originalidade absoluta, resultado comercial ou compatibilidade que não tenha sido verificada.

| Gate | Condição de aprovação | Evidência exigida |
| --- | --- | --- |
| G01 · Conceito | Tese específica transforma assunto, conteúdo e comportamento em decisões visuais. | Protagonista, silhueta, mídia e relações de composição escolhidos. |
| G02 · Identidade | Existe linguagem própria com coerência entre páginas e variação adequada às funções. | Amostras de pelo menos duas regiões diferentes do projeto, quando o escopo tiver mais de uma. |
| G03 · Narrativa | Cada seção acrescenta informação ou uma tarefa pertinente e mantém continuidade. | Roteiro dos títulos, perguntas respondidas e destinos das ações. |
| G04 · Composição | Prioridade, proporção, alinhamento, densidade e respiro estão resolvidos em todas as regiões. | Capturas por trecho e visão da sequência completa. |
| G05 · Tipografia | Arquivos, pesos, escalas, entrelinhas e quebras funcionam com o conteúdo final. | Renderização com fontes carregadas e verificação dos textos críticos. |
| G06 · Cor e acabamento | Cores por função, contraste, bordas, materiais e estados permanecem coerentes. | Componentes reais nos fundos e estados previstos. |
| G07 · Mídia | Todo ativo necessário existe, carrega e funciona no corte aprovado. | Arquivos resolvidos, dimensões, recortes e uso no componente final. |
| G08 · Demonstrações | Os registros fictícios estão completos e identificados, incluindo suas imagens e relações. | Conjunto demo renderizado e verificação de consistência entre páginas. |
| G09 · Componentes | Anatomia, variantes, dados e estados previstos estão presentes. | Instâncias reais com conteúdo curto, longo e variável quando aplicável. |
| G10 · Responsividade | A transformação preserva intenção, informação e uso nas larguras e entradas previstas. | Capturas e ações em desktop, celular e pontos de quebra relevantes. |
| G11 · Interação | Controles levam ao resultado declarado, com estados intermediários e recuperação apropriados. | Execução dos caminhos e estados que fazem parte do escopo. |
| G12 · Movimento | Animação tem função, preserva leitura e admite alternativa adequada quando necessária. | Estado inicial, transição, final, interrupção e versão de movimento reduzido, quando aplicáveis. |
| G13 · Conteúdo íntegro | Textos, preços, nomes, números, rótulos e páginas internas são coerentes. | Revisão do conteúdo renderizado e das relações entre registros. |
| G14 · Qualidade técnica | Rotas, ativos, build e integrações do escopo funcionam no ambiente previsto. | Execução real, erros relevantes corrigidos e limitação material identificada. |
| G15 · Entrega | O projeto contém tudo o que foi assumido como concluído. | Escopo confrontado com a aplicação e pendências explícitas, se existirem. |

Uma nota média não compensa falha em um gate crítico. Uma tela inicial resolvida não aprova automaticamente o restante da página.

### Diagnóstico de resultado genérico e ação corretiva

| Sinal concreto | Variáveis que o agente deve rever | Correção exigida |
| --- | --- | --- |
| Trocar o nome da empresa torna a página aplicável a qualquer negócio. | CON-008, CON-011, CON-014, CPY-008, ART-020. | Inserir matéria específica na mensagem, na mídia e na estrutura principal; revisar a tese se ela não produzir diferença observável. |
| Todas as seções são título centralizado e três cards equivalentes. | NAR-002, COM, CMP-002, ORQ-015. | Escolher formato pelo tipo de informação; preservar repetição apenas onde ela ajuda comparar ou ler uma série. |
| Todos os títulos têm o mesmo peso de atenção. | TIP-002, TIP-017, CON-018, mapa de ritmo. | Resolver protagonistas por região e redistribuir tamanho, largura, posição e contraste. |
| O hero parece um bloco independente sem relação com o restante. | NAR-006, NAR-007, ART-001, COM. | Reutilizar relações de linguagem e estabelecer uma transição informativa real para o próximo trecho. |
| A fotografia poderia pertencer a qualquer serviço. | ART-002, ART-003, ART-020, MID. | Produzir mídia que mostre assunto, ação ou detalhe pertinente à promessa daquela região. |
| Um screenshot de interface contém dados sem relação com o produto. | DEM-005, CMP-025, MID. | Construir dados e estados representativos da tarefa real ou demonstrativa do produto. |
| Há mockup, mas falta o próprio conteúdo dentro dele. | DEM-003, DEM-004, MID-044, CMP-032. | Preencher a interface, gerar os ativos e integrar o estado final antes de aprovar. |
| Os depoimentos são apenas rótulo e texto curto sem pessoa ou imagem prevista. | DEM-007, DEM-009, DEM-010, CMP-011, CMP-012. | Completar as entidades, produzir seus retratos e resolver a composição demonstrativa inteira. |
| Todos os cards usam ícone aleatório para evitar produção de mídia. | ART-022, SUP-026, MID, CMP-001. | Escolher diagrama, imagem, objeto, texto ou comparação conforme a informação; materializar a escolha. |
| A página alterna fundos sem mudança de assunto ou intenção. | COR-018, COR-019, NAR-007. | Associar transições cromáticas à progressão narrativa e ajustar a sequência. |
| O mobile apenas comprime o desktop. | RSP, COM, TIP-024, MID. | Reordenar quando necessário, resolver recortes próprios e reconstruir o agrupamento para a largura disponível. |
| A seção foi aprovada com lorem ipsum, caixas vazias ou imagens provisórias. | CPY-036, MID-044, CMP-032, VAL. | Inserir conteúdo e mídia finais ou demo completos, renderizar novamente e revisar a composição. |
| O título mudou de linha e toda a seção perdeu equilíbrio. | TIP-006, TIP-011, TIP-024, TIP-042, CPY-012. | Conferir fonte e peso, depois conteúdo e largura; revisar a composição antes de reduzir a fonte por conveniência. |
| Um efeito decorativo encobre texto, atrasa a ação ou bloqueia rolagem. | MOT, SUP-018, CTL-011. | Reduzir, reposicionar ou substituir o efeito preservando a função visual necessária. |
| Há botões com a mesma aparência que prometem coisas incompatíveis. | CTL-001, CPY-020, CTL-007. | Ajustar hierarquia, rótulos e destinos em conjunto. |
| O formulário confirma algo que não aconteceu. | CPY-029, DEM-020, ENG, CTL-009. | Associar a confirmação ao resultado real; em demo, explicitar a simulação e completar seu fluxo. |
| Um detalhe visual muda de uma página para outra sem intenção. | SUP, CMP-031, ORQ-023. | Centralizar o contrato do componente e registrar variantes que tenham função real. |
| O código compila, mas a página contém cortes, assets quebrados ou estados vazios acidentais. | G04, G07, G09, G10, VAL. | Inspecionar o navegador e corrigir as regiões afetadas; build não encerra a verificação visual. |

Os IDs de família sem número indicam revisão do domínio relevante, não execução indiscriminada de todos os seus parâmetros.

### Ordem prática de refinamento

1. Corrigir ausência de conteúdo, mídia, rotas ou estados previstos.
2. Resolver coerência da oferta, da narrativa e da ação principal.
3. Corrigir composição, proporções, ordem e densidade.
4. Corrigir tipografia, quebras e relação entre texto e imagem.
5. Corrigir recortes, contraste, superfícies e prioridades visuais.
6. Validar transformação mobile e comportamento dos controles.
7. Refinar movimento, detalhes ópticos e acabamento que sustentam a identidade.
8. Revalidar somente as regiões afetadas e as dependências necessárias.

Essa ordem pode mudar quando um elemento de assinatura constitui o principal risco do projeto. Registrar a razão prática; evitar ciclos de polimento sem problema concreto.

### Relatório de divergência executável

```yaml
issue:
  element: identificador_da_regiao_ou_componente
  context:
    route: rota_testada
    viewport: largura_e_altura
    state: estado_observado
  expected: decisao_do_projeto_que_deveria_estar_materializada
  observed: resultado_real_encontrado
  impact: efeito_concreto_na_composicao_ou_na_tarefa
  owner: papel_responsavel
  parameter_ids: []
  correction: alteracao_concreta_a_executar
  recheck: evidencia_necessaria_apos_a_correcao
```

### Pacote final de um projeto produzido com estes parâmetros

| Item | Entrega mínima |
| --- | --- |
| Aplicação | Código e configuração suficientes para executar o escopo acordado no ambiente escolhido. |
| Conteúdo | Strings finais, registros completos, relações consistentes e dados demonstrativos identificados quando usados. |
| Ativos | Imagens, fontes, ícones, vídeos, posters e demais arquivos que a aplicação realmente utiliza. |
| Contrato resolvido | Tese, decisões estruturais, tokens, componentes e parâmetros ativos na versão entregue. |
| Verificação | Capturas e resultados necessários para sustentar os gates aplicáveis, sem alegar testes não executados. |
| Continuidade | Instruções curtas de execução e decisões necessárias para adicionar conteúdo sem perder a identidade. |

Não gerar documentos operacionais além do necessário para o porte do projeto. Esses itens podem estar concentrados em poucos arquivos claros. A documentação apoia a entrega; o produto utilizável permanece o resultado principal.

### Regra de conclusão

Entregar um projeto que expresse uma ideia própria em todas as suas camadas: conteúdo, composição, tipografia, cor, mídia, interação e código. Cada escolha ativa deste catálogo precisa estar resolvida, implementada e verificada na medida exigida por sua função. O resultado não termina no plano, no checklist nem na primeira dobra.

