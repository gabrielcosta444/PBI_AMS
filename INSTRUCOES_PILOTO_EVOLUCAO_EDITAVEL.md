# Piloto — Evolução mensal editável

Base: versão da branch main consultada no GitHub (árvore b7ca9bce22ec54cd21fab5d197512ae1d6cd2656). O visual de evolução mensal foi conferido pelo SHA do blob original 64c18065015a27dc3a87cc5ff00a600b2a48826b.

## Instalação (sem scripts)
1. Feche o Power BI Desktop. Salve/commite ou faça backup das alterações locais.
2. Extraia este ZIP na raiz do PBI_AMS, aceitando substituir o visual existente. Não substitui o modelo semântico, outros visuais ou fundos.
3. Abra o PBIP novamente.
4. Na primeira página, selecione o gráfico Evolução mensal e abra Formatar visual > Geral: título, subtítulo, efeitos (fundo/borda) e propriedades de tamanho/posição.
5. Confira que 3M, 6M, 12M e Tudo continuam funcionando e que os filtros laterais e os KPIs permanecem inalterados. O seletor é um visual independente; mova-o junto com o gráfico quando necessário.

## Decisão temporária deste piloto
Foi possível inspecionar a imagem original do GitHub, mas não materializar os bytes no ambiente local. Por isso, não substituímos o PNG: uma forma nativa cinza cobre a moldura e o título impressos antigos. A nova moldura branca, o título e o subtítulo pertencem ao próprio gráfico. A forma cinza deve ficar na posição original, abaixo do gráfico, até que o fundo seja editado definitivamente. Se mover o gráfico, mantenha a cobertura no lugar. Confira se a cor da cobertura coincide com a página e se o seletor está legível sobre o cabeçalho. Não foram criados grupos nesta etapa.

## Escopo e validação
- 1 visual existente alterado, 1 forma nova. Nenhuma mudança em medidas, consultas, filtros, IDs existentes, dataflow ou relações.
- JSON parseável, hash da base conferido, queries/objetos/filtros do gráfico comparados, limites de página e ordem de camada conferidos, ZIP testado.
- Não foi possível baixar o schema oficial 2.12.0 nem executar o Desktop; portanto, a validação integral do schema e da renderização está pendente. A forma segue o padrão PBIR de shape/rectangle e o gráfico mantém a estrutura existente.

## Desfazer
Feche o Desktop, restaure o arquivo Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/definition/pages/046b26eedf429928de17/visuals/b6c7740f73b6c1b18dbd/visual.json pelo seu backup/Git e remova a nova pasta Acompanhamento_Sales_Team/acompanhamento-sales-team.Report/definition/pages/046b26eedf429928de17/visuals/1027bbf75aa403dc9916. Nenhum outro arquivo do relatório foi modificado.
