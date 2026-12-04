# Filtro compartilhado de aging — Torres Técnicas

Base: commit f7d24caa04e878541d03adc476b51dbd08ff15a1 do PBI_AMS. Nenhum push foi feito.

Feche o Desktop, faça backup/commit local, extraia na raiz do repositório e substitua os quatro arquivos. Reabra o PBIP. Não há script para executar, nem mudança de dataflow, relações ou outras páginas.

## Comportamento
- O seletor existente no gráfico passa a controlar também a tabela; seleção única de 0 a 365 dias, inicial 10. A tabela mantém todos os critérios de card ativo e sua ordenação decrescente. Título dinâmico explicita o limite.
- Gráfico e tabela: aging estritamente maior que o limite. Ex.: com 10, entram 11 dias ou mais. Aging em branco não entra; com 0, o aging zero também não entra.
- Limpar filtros remove a seleção visual do parâmetro, mas a medida retorna 10 quando nenhuma seleção ou mais de uma seleção existe. Assim, o título mostra 10 mesmo se o seletor exibir Todos. Para retornar ao valor selecionado explicitamente, selecione 10.
- Filtros de torre, bloqueio e demais segmentadores existentes continuam valendo. KPIs gerais não são recortados pelo parâmetro desconectado.

## Validação
1. Abra a página sem filtros persistentes. Confira o seletor em 10 e os títulos.
2. Selecione 20 e depois 0; gráfico e tabela devem acompanhar. Verifique que não há linhas com aging <= limite, nem aging vazio.
3. Selecione uma torre e um status de bloqueio; confira tabela e gráfico. Compare número de IDs distintos da tabela com total do gráfico sob mesmo contexto, sem seleção de barras ou outros visuais.
4. Limpe filtros: títulos voltam ao limite 10. Confira KPIs e demais páginas.
5. Se tabela não responder, selecione o slicer > Formato > Editar interações > ícone Filtrar acima da tabela. O parâmetro é desconectado, mas a medida do filtro usa seu contexto.

Validação feita: correspondência dos três arquivos de origem com o commit consultado por checksum de conteúdo normalizado; JSON válido e referências de medida consistentes. DAX e renderização não executados no Power BI Desktop; teste local necessário.
