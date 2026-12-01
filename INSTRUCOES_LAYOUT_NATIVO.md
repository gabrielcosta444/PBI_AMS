# PBI AMS — Layout nativo nas três páginas

Base: árvore main b7ca9bce22ec54cd21fab5d197512ae1d6cd2656, mais o piloto de Evolução mensal já validado pelo usuário. Nenhuma alteração no repositório remoto.

## Aplicar (sem scripts)
1. Salve e feche o Power BI Desktop. Faça backup/commit local antes de extrair. Este ZIP pressupõe a base consultada e o piloto anterior já aplicado.
2. Extraia na raiz do PBI_AMS, aceitando substituir os arquivos existentes. Não execute scripts.
3. Abra o PBIP. Confira as três páginas e os filtros.
4. Em cada gráfico, cartão ou tabela, Formatar visual > Geral: título, subtítulo, efeitos (fundo/borda), tamanho e posição. Os filtros e cabeçalhos da sidebar também estão em elementos nativos. Se desejar mover vários itens juntos, selecione-os no Painel de seleção e agrupe pelo próprio Desktop.

## O que foi feito
- 30 blocos analíticos com título/fundo/borda próprios do visual: 9 Visão Geral (incluindo piloto), 10 Carteira, 11 Torres. 16 KPIs, 12 gráficos, 2 tabelas.
- Os três recursos de fundo registrados existentes foram substituídos por fundos limpos de 1920 × 1080, mantendo a marca e o gradiente. Logo reaproveitado do SVG original do projeto; PNG da Visão Geral reconstruído a partir desse SVG. A região escura atrás do logo permanece na imagem; a parte inferior da sidebar, rótulos e títulos de página são nativos.
- 49 elementos nativos de apoio (formas e caixas de texto) na sidebar/cabeçalho; os segmentadores existentes e botões permanecem os mesmos. Os dois seletores especiais continuam independentes. Filtro rápido da tabela Carteira foi deslocado para o cabeçalho e trazido à frente para evitar sobreposição com a tabela.
- Legendas do aging por State e dependências passaram a ser nativas. Os nomes das séries existentes podem ficar um pouco mais longos que as legendas impressas antigas.
- Forma cinza temporária do piloto permanece no arquivo, oculta (isHidden), porque extrair um ZIP não remove arquivos. Pode excluí-la no Painel de seleção se desejar; não é mais necessária.
- Não foram criados grupos PBIR. Pequenas diferenças em sombras, detalhes roxos dos KPIs, tipografia, dimensões e espaçamento são esperadas. O título agora pertence ao próprio KPI/gráfico/tabela, sem decoração roxa separada.

## Verificações realizadas
- Reconstrução de 28 arquivos de visuais a partir da versão consultada do GitHub conferida por hash FNV-1a do JSON canônico; gráfico de bloqueios confirmado pelo SHA Git do arquivo do ZIP anterior; gráfico de evolução preservado do piloto; filtro rápido conferido por hash.
- Consultas, tipos de visuais, filtros, ordenação e propriedades de interação preservados. Somente formatação, posição, legendas nativas em dois gráficos e recursos de fundo foram alterados. Nenhum arquivo do modelo, dataflow, medidas, report.json ou page.json foi alterado.
- Checagens locais de integridade de ZIP, parsing JSON/SVG/PNG, dimensões, IDs, posição e não sobreposição dos blocos analíticos. Não foi possível executar a validação integral do schema 2.12.0 nem abrir no Power BI Desktop. Confirme que os rótulos dos KPIs e subtítulos cabem, os seletores não encobrem dados, as legendas são visíveis e os filtros funcionam. A validação do piloto não garante a renderização de todos os demais tipos de visual.

## Reverter
Feche o Desktop. Restaure os arquivos modificados pelo Git/backup local e remova os novos objetos listados em NOVOS_VISUAIS_LAYOUT_NATIVO.txt se necessário. Se já tinha aplicado o piloto, restaure também a versão do piloto e sua cobertura original.
