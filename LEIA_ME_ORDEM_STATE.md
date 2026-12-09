# Correção da ordem — Permanência por State

Base conferida: commit `bb8de70a17640e60e9ce88390e3a2d171a86fba4` do PBI_AMS (09/12/2026).

## Motivo
O visual tentava ordenar por MIN(OrdemState), que deixou de fazer parte das projeções após a retirada do campo do tooltip. O histórico do projeto registra que classificar diretamente State pela coluna DAX OrdemState causou dependência circular. A correção passa a calcular OrdemState em Power Query no Desktop (mesmo mapeamento, mesmo lineageTag) e registra `sortByColumn: OrdemState` na coluna State. O visual passa a classificar pelo próprio State em ordem decrescente, com a classificação semântica operacional. A medida de percentual da carteira também remove o filtro da chave de ordem no denominador, para preservar a proporção por State.

## Aplicação
1. Feche o Power BI Desktop. Faça commit ou backup das alterações locais.
2. Extraia este ZIP na raiz do repositório PBI_AMS, onde existe a pasta Acompanhamento_Sales_Team.
3. No terminal, execute `python aplicar_ordem_state.py` (simulação). Se não houver erro, execute `python aplicar_ordem_state.py --aplicar`.
4. Reabra o PBIP e atualize os dados do modelo. A ordem agora é uma coluna de origem do Power Query local, portanto é necessário atualizar o modelo para materializá-la. Não é necessário modificar ou reimportar o dataflow.
5. Confirme a ordem do gráfico (de cima para baixo: Approval, Build, Planning, Triage, Next, New, para etapas com dados). Confirme que o tooltip não tem Ordem da etapa e que os percentuais e cores permanecem iguais. Confira também o gráfico Carteira atual por State e seus percentuais na Visão Geral, e Bloqueios por State, que mantêm ordem crescente. A ordenação padrão de outros visuais que utilizam Proposals[State] poderá seguir a nova classificação semântica.
6. Salve, versione e publique novamente no mesmo workspace, confirmando a substituição dos itens existentes. Confira os gráficos no Service e a configuração de atualização do modelo.

O aplicador altera apenas Proposals.tmdl, _Medidas.tmdl e aging_state/visual.json. Ele preserva as alterações locais que não envolvam os trechos-alvo, verifica os pré-requisitos antes de gravar e cria cópias dos arquivos originais em uma pasta de backup ao lado do repositório. Não modifica dados do DevOps, partições de outras tabelas, dataflow, hyperlinks, filtros, cores, medidas de aging ou demais visuais. Não realiza push nem publicação.

Validação: conferência estática dos trechos do commit e teste do aplicador. O processamento TMDL/DAX/M e a ordenação efetiva devem ser validados no Power BI Desktop e no Service.
