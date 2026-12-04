# Filtros de torre técnica vinculada e homologação do aging

Base: commit `5aba312d72c0736852bef73ffc1071a3c523d334` (main). O repositório já contém o dataflow v6.4 e o aging novo. Este ZIP substitui apenas dois arquivos de definição do modelo e dois rótulos existentes, adiciona duas tabelas, seis visuais e quatro consultas de homologação. Não altera partições M, medidas existentes ou arquivos da página Torres Técnicas. Não contém dados nem credenciais.

## Aplicação
1. Feche o Power BI Desktop. Confirme `git status` e faça um commit/backup das suas alterações locais. Se `model.tmdl` ou `relationships.tmdl` tiverem mudanças posteriores ao commit base, faça merge manual em vez de sobrescrever.
2. Extraia o ZIP na raiz do repositório, aceitando substituir os quatro arquivos existentes. Não é necessário executar script Python.
3. Abra o PBIP, atualize os dados/modelo e confira as duas novas tabelas. As relações antigas ficam intactas. Verifique no modelo que a relação ponte → Proposals é bidirecional e a relação dimensão → ponte é unidirecional. Não conecte a nova dimensão à dimensão operacional.
4. Confira os filtros novos, os rótulos e os botões Limpar filtros. Se o seletor de período ou qualquer visual não responder como esperado, confira Editar interações.
5. Na Exibição de consulta DAX, cole e execute individualmente cada arquivo em Homologacao (não são scripts para rodar no terminal). Não use a opção de atualizar medidas ao executá-los.

## Regras
- O filtro de classificação continua baseado em ProjectWorkTypes. A torre vinculada é derivada da área atual do card, usando DimTorreTecnica, sem restringir o State do card ou da proposta. Sales Team e demais áreas marcadas como Não técnica ficam fora da dimensão comercial; categorias de área não identificada/a revisar são mantidas quando mapeadas, para transparência.
- Seleção múltipla usa união de propostas; a classificação e os demais filtros se intersectam. Sem selecionar torre, propostas sem vínculo continuam no universo. Selecionar explicitamente todas as torres disponíveis pode não equivaler a limpar o filtro, pois propostas sem torre não têm linha na ponte.
- Eventos históricos usam vínculos atuais, não vínculos históricos. O aging ainda é a aproximação de entrada no Build vigente, não o instante exato de reentrada na coluna Technical Proposal.
- O aging de cards compartilhados usa a maior permanência das propostas elegíveis; esta regra precisa de homologação de negócio.

## Aceitação
- 01: no snapshot anteriormente conferido havia 26 propostas em Technical Proposal; o total pode mudar com refresh. Não confundir propostas com cards. Verificar zero propostas elegíveis sem entrada e zero cards sem aging válido, ou investigar cada exceção. Limite 60 deve retornar quantidade menor ou igual à de 30. Bloqueados <= monitorados.
- 02: selecione alguns IDs no DevOps e confirme vínculo, data do Build vigente e aging. Inclua um card com State Closed e outro com múltiplas propostas se existirem; State técnico não deve excluir cards elegíveis. Data inferida na consulta tem granularidade de dia.
- 03: as duas contagens por torre devem coincidir; selecionar SAP deve retornar propostas ligadas a SAP (mesmo que ProjectWorkTypes seja outro). Validar duas torres com proposta compartilhada.
- 04: os dois pares de totais devem coincidir e duplicidades na ponte = 0. Compare KPIs das três páginas com a versão anterior sem filtro; limpe filtros e confirme retorno ao baseline. Verifique também o período nos indicadores históricos e a carteira que ignora calendário.
- Validação estrutural dos arquivos feita fora do Desktop. A execução DAX, recálculo das tabelas e renderização ainda dependem de teste no seu ambiente.
