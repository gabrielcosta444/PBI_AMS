# Seletor de dias sem avanço — Carteira e Gargalos

Base GitHub: f7d24caa04e878541d03adc476b51dbd08ff15a1.

Feche o Power BI Desktop, faça backup/commit das alterações locais e extraia o ZIP na raiz de PBI_AMS. Reabra o PBIP e atualize o modelo. Não há script, publicação ou alteração de dataflow. Se `model.tmdl` ou `FiltroRapidoCarteira.tmdl` tiverem mudanças locais posteriores à base, faça merge em vez de sobrescrever.

## Regras
- Seletor desconectado 0–365 dias, seleção inicial e fallback 15 dias. Independe do parâmetro de aging técnico.
- Sem avanço: proposta aberta válida em New, Next, Triage, Planning ou Build com StateChangeDate preenchida, anterior a hoje menos o limite. Estritamente maior, em dias corridos. Approval não entra.
- O KPI usa a mesma contagem da opção Sem avanço do filtro rápido, inclusive o filtro de dependência. A opção selecionada na tabela não altera o KPI.
- A opção Todas é união dos critérios de ação; pode mudar porque inclui Sem avanço. As demais opções não mudam pelo limite.
- Mantida a medida antiga fixa CG Sem avanço >15 dias para compatibilidade; o KPI usa CG Sem avanço dinâmico. A medida legada em _Medidas sobre ChangedDate também não foi alterada.
- Após limpar filtros, fallback efetivo 15, mesmo que o seletor esteja visualmente vazio.

## Homologação no Desktop
1. Verificar abertura e refresh, título e seleção inicial de 15.
2. Selecionar Sem avanço na tabela e conferir número do KPI, contador do botão e número de IDs distintos da tabela (sem filtros exclusivos do visual ou seleções de outros gráficos).
3. Alterar limite para 5, 10, 30, 60. Conferir que os números acompanham o limite. Uma proposta com exatamente X dias fica fora; X+1 entra se elegível. Datas vazias não entram.
4. Conferir seleção de outras opções rápidas, incluindo Todas, e filtros laterais, especialmente dependência e torre vinculada. KPI Sem avanço deve continuar mostrando seu total, não a opção rápida escolhida.
5. Limpar filtros; verificar fallback 15; verificar que os demais KPIs, gráficos e página Torres Técnicas não foram afetados.
6. Conferir posição do dropdown e ausência de sobreposição com título nos diferentes zooms. Se necessário, Editar interações: o seletor deve filtrar KPI, filtro rápido e tabela; nenhum outro visual precisa de interação.

Validação realizada: reconstrução de arquivos de base verificada com hashes do GitHub, JSON parseável, dependências e posições estáticas verificadas. Não houve execução de DAX ou renderização no Desktop neste ambiente.
