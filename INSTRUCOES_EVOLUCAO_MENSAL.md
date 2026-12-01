# Evolução mensal e ordem de bloqueios por State

Base remota consultada: main, 20d57d7e9689e45e48b08b1fa35ede3b4824c431. O pacote é incremental: não inclui dataflow, medidas comerciais, mapeamento de torres, demais páginas ou recursos de fundo. Não altera o tratamento de Sales Team nesta etapa.

## Aplicar
1. Salve e feche Power BI Desktop. Faça backup/commit de suas alterações locais. Confira especialmente `model.tmdl` e `Calendario.tmdl`; se foram editados após a versão de referência, mescle em vez de sobrescrever.
2. Extraia o ZIP na raiz PBI_AMS e aceite a substituição dos arquivos existentes. Não execute scripts.
3. Reabra `Acompanhamento_Sales_Team/acompanhamento-sales-team.pbip`. Atualize o modelo se necessário.

## Evolução mensal
- Gráfico nativo de três linhas, interpolação linear, marcadores pequenos, cores anteriores, eixo de data contínuo (primeiro dia de cada mês, MMM/yy), legenda no topo, intervalo dinâmico no título interno, zoom desligado.
- Segmentador nativo horizontal 3M / 6M / 12M / Tudo, com 12M salvo na definição. A tabela desconectada não cria relações e apenas a nova medida de filtro do gráfico consulta o seletor. As medidas comerciais originais são as três séries; não há alteração dos KPIs.
- O último dia de referência é o maior dia do calendário permitido pelos filtros externos e não posterior a TODAY(). A janela inclui o mês corrente, mesmo parcial, e termina no último mês permitido; para um ano passado, termina em dezembro. Tudo mostra o período externo até hoje. Seleções não contíguas não são preenchidas com anos excluídos. O ano atual em janeiro/fevereiro pode conter menos meses do que a janela. Meses futuros excluídos; o calendário preexistente não é encurtado.
- Limpar filtros mantém o botão nativo existente; se a seleção do novo slicer for apagada, a medida usa 12M por fallback. O botão pode ficar sem destaque visual após limpar; para restaurar explicitamente o destaque, clique em 12M. Não se substituiu o botão por bookmark para evitar afetar filtros existentes. O comportamento visual de seleção, título dinâmico e eixo contínuo depende do Desktop.

## Bloqueios por State
- Mantém o gráfico de colunas e o recorte de States existente. Ordenação ascendente por MIN(Proposals[OrdemState]) como tooltip, seguindo a técnica já presente no visual aging_state. Não altera sortByColumn de State nem a coluna OrdemState.
- Ordem: New, Next, Triage, Planning, Build, Approval. States sem registros podem não aparecer, respeitando o filtro atual.

## Validar no Desktop
1. Verifique que abre sem erro; a tabela SeletorPeriodoEvolucao tem 4 linhas e nenhuma relação. MesInicioEvolucao é data e o eixo usa a coluna, não hierarquia de data.
2. Período Todos: testar 3M, 6M, 12M e Tudo. Período 2025: 3M = out-dez, 6M = jul-dez, 12M/Tudo = jan-dez. Período atual: não mostra meses posteriores ao mês corrente. Ano futuro sem dados: gráfico vazio. Testar mudança de ano mantendo janela selecionada.
3. Compare valores mensais com as três medidas existentes para os mesmos filtros. Os cinco KPIs e demais gráficos devem ficar inalterados ao trocar somente a janela. O filtro lateral continua funcionando. Teste Limpar filtros; se não houver seleção visível, a janela deve retornar a 12M; clique em 12M para destacar.
4. Confirme rótulos, cores, marcadores, ausência de suavização, posição do seletor e título interno. Se o Power BI ignorar formato do eixo ou título, ajuste pelo painel Formatar visual (eixo X contínuo; título fx = EV Intervalo exibido). 
5. Em Carteira e Gargalos, confirme a ordem New → Next → Triage → Planning → Build → Approval para os modos Interno/Externo. Verifique que os valores não mudaram. Se necessário, menu do visual > Classificar eixo > Ordem da etapa > Crescente. 

Validação realizada: parse JSON, referências e estrutura, mudança isolada da ordenação do visual, integridade do ZIP e 8 cenários simulados de janela temporal. Não houve execução do motor DAX, renderização PBIR ou abertura do Desktop neste ambiente. Não houve push ao GitHub.
