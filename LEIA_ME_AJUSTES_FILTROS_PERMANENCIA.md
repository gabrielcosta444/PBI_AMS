# Ajustes finais — filtros e permanência por State
Base conferida: commit 175132d23ea1b5488fe1335dfd163cb2020dbe43. Os 24 JSONs-base foram comparados com o GitHub antes das alterações.

## Aplicação
Feche o Desktop, faça backup/commit do projeto local, extraia na raiz de PBI_AMS e substitua os arquivos. Reabra o PBIP. Nenhum script é necessário. Se houver mudanças locais nos mesmos visuais após esse commit, compare os arquivos antes de sobrescrever.

## Alterações
- Rótulos dos filtros das três páginas: fonte e cor branca suave (#ECE9EF, 17px) do layout anterior; rótulos e campos atuais mantidos. Separador geral cinza (#77757D), como no layout anterior.
- Visão Geral: contorno do filtro de torre vinculada igual ao dos demais filtros, linha extra ocultada (não é preciso excluir arquivos); segmentador permanece funcional. Nenhum filtro de dados foi removido.
- Carteira e Gargalos: barras horizontais empilhadas, ordem decrescente da etapa (Approval, Build, Planning, Triage, Next, New). Subtítulo desativado. Rótulos de dados habilitados, tamanho de fontes e espaçamento ajustados para aproveitar melhor o espaço. O seletor Qtd./% permanece inalterado, incluindo seu estado salvo e medidas.
- A escala em Qtd. continua linear, automática e comum às etapas; não se trunca Approval nem se aplicam transformações aos valores. O modo % permite comparar a composição das etapas independentemente do volume. Rótulos podem ser omitidos automaticamente pelo Power BI quando o segmento for pequeno demais. Os tooltips continuam exibindo as quantidades. Caso necessário, no Desktop ajuste Eixo Y > Layout > Altura mínima da categoria, para acomodar as seis etapas, e habilite Rótulos totais caso queira os totais (em % eles podem mostrar 100%).
- Nenhum outro gráfico, KPI, tabela, segmentador, subtítulo, TMDL ou fonte de dados foi modificado. Não há alterações em outros subtítulos que o usuário removeu.

## Homologação no Desktop
1. Confirmar filtro técnico com mesmo estilo dos comerciais e que continua funcional.
2. Confirmar ordem de Approval até New, nos dois modos, com todas as categorias disponíveis que possuem dados.
3. Conferir contraste, rótulos e rolagem na resolução utilizada. A validação foi estática; não foi possível testar a renderização no Power BI Desktop.
4. Confirmar que subtítulos removidos não voltaram e que filtros e demais medidas permanecem inalterados.
