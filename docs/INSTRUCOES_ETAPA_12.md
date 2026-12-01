# Etapa 12 — Redesign Torres Técnicas e identidade comum
Base GitHub: 50f658f0348aeba7f1717dabc113f6bdedb39865.

## Instalar
1. Salve suas alterações locais, feche o Power BI Desktop, faça backup/commit.
2. Extraia este ZIP na raiz PBI_AMS, aceite mesclar/substituir. Não execute scripts. Nenhum arquivo precisa ser excluído.
3. Abra o PBIP novamente. Confira a tabela _MedidasTorres (21 medidas) e as três páginas.

## Regras
- TT Cards em atraso: card técnico ativo e vinculado a proposta comercial válida, com TargetDate preenchida e anterior a TODAY(). Prazo é interpretado como vencimento técnico; não usamos o recorte pré-Approval das propostas comerciais. Confirmar que TargetDate corresponde ao prazo técnico e que os States ativos do modelo representam o processo da torre.
- Tempo médio no State atual: média entre IDs distintos dos cards ativos, usando a última mudança de State (StateChangeDate). Datas vazias ou futuras são excluídas; não mede duração histórica das etapas.
- Donut: cada categoria conta propostas distintas por torre; as proporções representam associações proposta–torre. Uma proposta pode estar ligada a mais de uma torre. Não mostrar total da rosca como se fosse total de propostas únicas. KPI continua contando propostas distintas globalmente. Não foi aplicado Top N, para não ocultar torres.
- Bloqueios por torre: composição bloqueado, não bloqueado, sem status; quantidade total é a soma das três categorias. Taxa permanece no tooltip. Legendas claras, rótulos brancos dentro das barras roxas e escuros nas barras claras (configuração de séries). Rótulos externos mantêm texto escuro. O visual nativo pode reposicionar/suprimir valores conforme espaço.
- Logo: contornos vetorizados a partir da marca branca presente no fundo do PBIX antigo enviado pelo usuário. Não é arquivo vetorial oficial de alta resolução; preserva o desenho de origem. A palavra Sales Team foi retirada do topo e rodapé.
- A sidebar e o cabeçalho usam as mesmas coordenadas, cores, espaçamentos e tipografia. O conteúdo da Visão Geral permanece intacto. Sem novos relacionamentos, sem mudança no Dataflow, sem alterações na tabela operacional.

## Validar no Desktop
1. Abra as três páginas e confira marca, gradiente e filtros. Teste Limpar filtros.
2. Torres: confira seis KPIs e quatro gráficos. Compare cards em atraso com uma amostra de TargetDate; prazo de hoje não é atraso; fechado não conta.
3. Selecione uma torre e um cliente, confirme os KPIs, as categorias do donut e a tabela. Não compare soma das fatias com o KPI de propostas únicas.
4. Confira o tempo no State atual para card conhecido; compare com data de última mudança e não CreatedDate.
5. Verifique rótulos brancos em segmentos roxos. Caso o Desktop ignore formatação por série, ajuste no painel Formatar visual > Rótulos de dados > Personalizar série. Confirme aparência do donut (cores do tema atual) e etiquetas externas do gráfico de colunas.
6. Verifique tabela e filtros rápidos da Carteira e Gargalos; não foram alterados. Faça commit/push após a validação.

Validação executada: integridade do ZIP, parse JSON/SVG, nomes de campos/medidas das Torres e limites de posicionamento; fundos renderizados em PNG. Não houve execução no motor DAX/Power BI Desktop. Não incluir cache nem dados corporativos brutos no Git.

## Arquivos alterados/criados
- Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/StaticResources/RegisteredResources/ams_carteira_gargalos_layout20261127.svg
- Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/StaticResources/RegisteredResources/ams_torres_tecnicas_layout20261130.svg
- Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/StaticResources/RegisteredResources/ams_visao_geral_layout202611260901.png
- Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/definition/pages/046b26eedf429928de17/visuals/a05f01c0a1114e2b9d01/visual.json
- Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/definition/pages/046b26eedf429928de17/visuals/a05f02c0a1114e2b9d02/visual.json
- Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/definition/pages/046b26eedf429928de17/visuals/a05f03c0a1114e2b9d03/visual.json
- Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/definition/pages/046b26eedf429928de17/visuals/a05f04c0a1114e2b9d04/visual.json
- Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/definition/pages/046b26eedf429928de17/visuals/a05f05c0a1114e2b9d05/visual.json
- Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/definition/pages/c7f3b2a1e4d948d6b109/visuals/blocked_reason/visual.json
- Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/definition/pages/e7d18c6a93b54f0ea821/visuals/002d2fc23ffb57c6a5b0/visual.json
- Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/definition/pages/e7d18c6a93b54f0ea821/visuals/171916c900f758f78492/visual.json
- Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/definition/pages/e7d18c6a93b54f0ea821/visuals/48c7f61f913d512cb201/visual.json
- Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/definition/pages/e7d18c6a93b54f0ea821/visuals/662e61f6ef6f551b81d1/visual.json
- Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/definition/pages/e7d18c6a93b54f0ea821/visuals/6d03a2b4a107570f84b5/visual.json
- Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/definition/pages/e7d18c6a93b54f0ea821/visuals/bc8b9cd7874d56dcafee/visual.json
- Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/definition/pages/e7d18c6a93b54f0ea821/visuals/c8d1ef5a6b9e40c288a1/visual.json
- Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/definition/pages/e7d18c6a93b54f0ea821/visuals/ce44bb46c4405930bdcf/visual.json
- Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/definition/pages/e7d18c6a93b54f0ea821/visuals/da1459757cbe55448ccc/visual.json
- Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/definition/pages/e7d18c6a93b54f0ea821/visuals/e9a909f3ba4b5e6884bd/visual.json
- Acompanhamento_Sales_Team/acompanhamento-sales-team.SemanticModel/definition/tables/_MedidasTorres.tmdl
