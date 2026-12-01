# Etapa 10 — Torres Técnicas

Base GitHub: `dceb991c9f5fcb57bf9f354d508b8e6c963f3013` (Etapa 09 já versionada).

## Instalação
1. Salvar alterações intencionais, fechar completamente o Power BI Desktop e fazer commit/backup.
2. Extrair este ZIP na raiz `PBI_AMS`, mesclar pastas e substituir os dois JSON de metadados. Não criar uma pasta aninhada extra.
3. Abrir o PBIP. A página Torres Técnicas deve abrir como terceira aba. Nenhum script é necessário.

## Escopo
- Página nova 1920×1080, cinco cartões, quatro gráficos nativos em grade 2×2, seis slicers, botão Limpar filtros e tabela nativa.
- Nenhuma alteração nas duas páginas existentes, no TMDL, nas relações ou no Dataflow. O pacote substitui apenas `definition/report.json` e `definition/pages/pages.json` (preservando recursos, configurações e ordem anteriores), cria a página e seu SVG registrado.
- Foto da carteira ativa vinculada a propostas válidas: sem período, para não sugerir fotografia histórica. Cards ativos conforme Etapa 09: Enabler/Demanda/Demand, State preenchido e diferente de Closed. A classificação de torre é a da DimTorreTecnica (AreaPath real); áreas a revisar não são ocultadas.
- Bloqueio técnico: `TechnicalWorkItems[Blocked] == TRUE()`; não misturar InternalBlock sem confirmar semântica. Gráfico inclui status desconhecido quando há valores em branco e mostra taxa de bloqueio no tooltip. A soma das três categorias deve corresponder aos cards ativos.
- Propostas impactadas são propostas válidas relacionadas a pelo menos um card ativo, não prova de impacto causal. Contagem distinta por torre; somar as barras pode duplicar propostas ligadas a várias torres. Aging em dias desde CreatedDate, não permanência no State. Torres ativas conta apenas grupos identificados.
- Filtro Cliente da proposta usa Proposals[AMSClient]; medidas cruzam o vínculo sem bidirecionalidade global. Tabela usa WorkItemId técnico, não o ID comercial; IDs/clientes relacionados são listas distintas. A tabela pode ter rolagem horizontal. Totais desativados.

## Testes no Desktop
1. Confirme as três abas, cinco KPIs sem erros e gráficos legíveis. Se medida estiver ausente, feche e reabra o PBIP.
2. Selecione uma torre, um responsável técnico e tipo de card; KPIs e tabela devem respeitar as seleções. Selecione cliente da proposta e confirme com um ID de card vinculado.
3. Cards ativos devem ser a soma de bloqueados, não bloqueados e sem status. Verifique o tooltip de percentual. Closed e State vazio não devem entrar nas contagens ou tabela; o slicer State pode listar estados sem cards ativos, que retornam zero.
4. Verifique um card associado a mais de uma proposta: deve aparecer uma vez na tabela, com IDs relacionados no texto; propostas impactadas são contadas distintamente.
5. Verifique a ordenação decrescente e o botão Limpar filtros. No Desktop, use Ctrl+clique se a ação exigir isso no modo edição.
6. Se a tabela mostrar Broken_Filters, confirme que a medida `TT Exibir card ativo` não apresenta erro no editor DAX. Remova/recrie somente o filtro do visual pelo Desktop: arraste a medida de _MedidasTorres para Filtros neste visual, escolha igual a 1 e aplique. Se o visual não renderizar, remova o filtro inválido antes de adicioná-lo novamente. Não inclua a medida como coluna visível. Salve e valide.
7. Confirme as categorias Outras áreas (revisar)/Não identificado antes de aprovar o mapeamento das torres.

Validação executada fora do Desktop: JSON/XML parseáveis, IDs/caminhos únicos, geometria, referências às medidas da Etapa 09, registro do recurso e integridade ZIP. A execução DAX, formatação final e interações precisam de teste no Desktop autenticado.
