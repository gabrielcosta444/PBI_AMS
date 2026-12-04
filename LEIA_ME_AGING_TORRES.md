# AMS — Aging das torres técnicas (dataflow v6.4)

## Instalação incremental

Requisito: Python 3.9+; não há dependências externas. O aplicador opera sobre os arquivos locais, preservando as partições M e o ID do dataflow v6.4. Não executa commit, push ou publicação. É necessário ter salvo o PBIP após Fechar e Aplicar das seis consultas.

1. Feche o Power BI Desktop. Faça também um commit local ou backup do seu trabalho, se desejar.
2. Extraia os dois arquivos do ZIP na raiz de `PBI_AMS` (a pasta que contém `Acompanhamento_Sales_Team`).
3. No terminal da raiz, execute `python aplicar_aging_torres.py` para listar os arquivos a alterar/excluir, sem gravar nada. Se o comando `python` não estiver disponível no Windows, tente `py`.
4. Confira o resultado da simulação. Execute `python aplicar_aging_torres.py --aplicar` (ou `py aplicar_aging_torres.py --aplicar`). O aplicador salva uma cópia dos arquivos afetados e um manifesto numa pasta irmã do repositório, com nome `PBI_AMS_backup_aging_...`.
5. Reabra `Acompanhamento_Sales_Team/acompanhamento-sales-team.pbip`, atualize os dados e salve. Não execute o aplicador uma segunda vez: ele interrompe se identificar que a alteração já foi aplicada.

Se a simulação indicar que uma das seis tabelas não aponta para o dataflow v6.4, confira o Editor Avançado, clique em Fechar e Aplicar, salve e feche o PBIP antes de tentar novamente. O script não modifica automaticamente a origem das consultas.

## Mudanças

- `Proposals.tmdl`: preserva a partição existente, registra `CurrentBoardColumn` se necessário e acrescenta `DataEntradaTechnicalProposal` (último período vigente em Build, somente quando a coluna atual é Technical Proposal).
- `_MedidasTorres.tmdl`: modifica as medidas de cards em acompanhamento, propostas impactadas, aging do card, data válida, IDs e clientes relacionados; mantém os nomes/lineage das medidas existentes. As medidas de bloqueio, média/mediana, torres ativas e filtro da tabela passam a utilizar a nova população pelas dependências já existentes. Acrescenta limite de aging, contagem acima do limite e título dinâmico. Medidas antigas de atraso/tempo no State ficam no modelo por compatibilidade, mas não são apresentadas nos novos visuais.
- `LimiteAgingTorres.tmdl` e `model.tmdl`: parâmetro desconectado de 0 a 365 dias. Seleção inicial de 30, fallback de 30 se limpar a seleção. Nenhum relacionamento novo.
- Página Torres Técnicas: cinco KPIs; KPI de atraso ocultado; gráfico antigo de tempo no State substituído por barras horizontais com contagem real de cards acima do limite por torre; seletor dropdown de dias no gráfico; atualização da tabela e dos rótulos; remoção do filtro e coluna State técnico; filtro de página para excluir áreas não técnicas (preserva filtro equivalente se já existir). Remove os elementos estáticos conhecidos da prévia, se presentes.
- As outras duas páginas, os recursos gráficos, as medidas comerciais, o dataflow e os relacionamentos permanecem intactos.

## Regras adotadas

- Card em acompanhamento: tipo Enabler/Demanda/Demand vinculado a pelo menos uma proposta válida atualmente em Build e Technical Proposal, independentemente do State técnico. Excluir propostas Duplicate Proposal e Incorrect Demand Creation e áreas classificadas como Não técnica. Áreas ainda não classificadas permanecem disponíveis para diagnóstico, exceto se filtro existente mais restritivo as excluir. A medida de torres ativas conta apenas grupos identificados.
- Aging: dias corridos desde a entrada no período vigente de Build. Para um card com várias propostas elegíveis, considera a data válida mais antiga (maior aging); card distinto contado uma única vez. Se não houver nenhuma data válida, aging em branco (card continua na população em acompanhamento). Limite é estritamente maior, não maior ou igual.
- Esta é uma aproximação baseada no fluxo acordado: Technical Proposal é a primeira coluna de Build. Se houver retorno dentro de Build sem mudança de State, a idade será medida desde a entrada em Build, não desde o retorno à coluna. Vínculo atual não prova que o card técnico esteve pendente durante todo o intervalo. Blocked continua usando o campo técnico disponível; a confiabilidade desse campo ainda deve ser homologada.
- A medida de propostas impactadas identifica vínculos, não demonstra impacto causal. Uma proposta pode aparecer em várias torres; somar os setores por torre não necessariamente reproduz o total distinto de propostas.

## Homologação no Desktop

- Verifique que `Proposals[CurrentBoardColumn]` e `Proposals[DataEntradaTechnicalProposal]` aparecem. Para uma Proposal em Technical Proposal, confira a data em `ProposalStateHistory` (State=Build, EmAndamento=true). Para uma Proposal fora da coluna, a data calculada deve ser vazia.
- Verifique que o KPI Cards em acompanhamento corresponde ao DISTINCTCOUNT de TechnicalWorkItemId ligados a propostas elegíveis. Uma Proposal pode ter vários cards, e um card pode ter várias Proposals.
- Compare alguns IDs da tabela operacional com o DevOps. Uma Proposal que entrou em Build há 40 dias e continua em Technical Proposal deve transferir 40 dias ao card (ou mais, se houver outra Proposal elegível mais antiga). Um card ligado exclusivamente a uma proposta em Approval não deve aparecer. Um State técnico Closed não exclui automaticamente o card se a proposta ainda está em Technical Proposal.
- Selecione 15, 30 e 60 dias no dropdown: a contagem do gráfico não deve aumentar ao aumentar o limite. Os demais KPIs e gráficos não devem mudar por esse seletor, pois o parâmetro é desconectado e somente as medidas do gráfico o consultam. A soma das barras deve ser a quantidade de cards distintos acima do limite, respeitando o mapeamento de torre.
- Teste filtros de torre, cliente e responsável; verifique ausência de Sales Team e Administrativo GPTI; o botão Limpar filtros deve restaurar os filtros e o cálculo de 30 dias (mesmo se o dropdown exibir Todos).
- Verifique se as páginas Visão Geral e Carteira e Gargalos continuam funcionando.

Validação feita fora do Desktop: compilação do script, leitura/escrita de JSON, testes de aplicação em fixtures com os visuais reais dos ZIPs anteriores, versões com/sem a prévia, preservação da origem M e lineage das medidas, e interrupção na reaplicação. Não foi executado o motor DAX nem a renderização PBIR no Power BI Desktop; resultados e disposição visual precisam de conferência no ambiente real. O HEAD remoto conferido ainda era anterior à atualização local do dataflow; por esse motivo, o pacote aplica alterações no arquivo local, e não fornece substituições integrais baseadas no GitHub.
