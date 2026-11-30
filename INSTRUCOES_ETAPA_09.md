# Etapa 09 — Modelo e medidas de Torres Técnicas

Base do GitHub: `a2215551fcd42c4f9fa88a21b39b79352d5c54be`. Não altera as páginas 1 e 2, o Dataflow, as medidas comerciais, os filtros da carteira nem as relações já existentes.

## Instalação (sem scripts)

1. Fechar o Desktop, após salvar as alterações locais desejadas. Fazer commit ou backup.
2. Conferir se `model.tmdl` e `relationships.tmdl` não têm alterações locais não versionadas. O pacote usa os dois arquivos do commit base; se houver diferenças locais nesses arquivos, preservar suas alterações e acrescentar somente as novas referências e a nova relação, em vez de sobrescrevê-las.
3. Extrair este ZIP diretamente na raiz de `PBI_AMS` e confirmar a substituição de `model.tmdl` e `relationships.tmdl`. As duas novas tabelas são criadas na pasta `definition/tables`. Não excluir nada.
4. Abrir o `.pbip` no Desktop. Se as novas tabelas não aparecerem, fechar/reabrir o Desktop antes de editar; se necessário, atualizar o modelo com o Dataflow autenticado. Não apagar cache sem backup.
5. Validar as medidas usando cartões e tabelas temporários em uma página de teste (não modificar as páginas existentes). Salvar e versionar somente depois da validação.

## Escopo e regras

- Fotografia atual dos **cards técnicos vinculados a propostas válidas do Sales Team**. Não é a carteira completa das torres da AMS.
- Tipos: `Enabler`, `Demanda` e `Demand` (os dois últimos são variantes de demanda). Mantemos `TechnicalWorkItems[WorkItemType]` como filtro bruto. Não excluímos propostas fechadas dos vínculos: um card técnico ativo pode estar ligado a uma proposta fechada. Excluímos propostas administrativas (`Duplicate Proposal`, `Incorrect Demand Creation`), alinhando a validade comercial das outras páginas.
- Ativo: State preenchido, diferente de `Closed`. A exportação anterior contém esse estado terminal; confirmar se existem outros estados terminais na fonte atual. Nenhuma lista de states comerciais é aplicada aos cards técnicos.
- Bloqueio técnico conforme o plano: `TechnicalWorkItems[Blocked]` estritamente TRUE. Não é a união `Blocked OR InternalBlock` usada no KPI comercial da Carteira. O significado de `InternalBlock` nos cards técnicos precisa ser confirmado antes de incorporá-lo. FALSE e BLANK são separados; a taxa é bloqueados confirmados / todos os ativos. Se houver muitos desconhecidos, não interpretá-la como taxa de bloqueio completa.
- Impactadas: propostas distintas ligadas a cards ativos; não afirma causalidade. Para a visualização, preferir subtítulo “vinculadas a cards ativos”. A medida auxiliar `TT Propostas com cards bloqueados` restringe a vínculos com bloqueio confirmado.
- Aging: média de dias corridos desde CreatedDate, sem duplicar por links, excluindo datas vazias/futuras; mediana auxiliar. Não equivale a tempo na etapa.
- Carteira atual ignora `Calendario` comercial, pois ele se relaciona com a data de criação da proposta, não com a data de criação do card técnico. Não há filtro temporal ou série histórica nesta etapa.
- Filtros técnicos (State, AssignedToUserName, WorkItemType, Blocked, DimTorreTecnica) e filtros comerciais (cliente, responsável, etc.) chegam à ponte pelas relações existentes. As medidas de quantidade contam IDs distintos na ponte; não há bidirecionalidade global. Filtros comerciais não propagam diretamente às linhas da tabela técnica: usar `TT Exibir card ativo = 1` no visual da etapa 10, configurado pelo Desktop. Filtros em tabelas auxiliares de dependências não foram adicionados a esta página.

## Mapeamento provisório de torre

`DimTorreTecnica` tem uma linha por AreaPath distinto e uma relação ativa 1:* unidirecional para `TechnicalWorkItems.AreaPath`. A classificação considera padrões de caminho vistos em uma exportação anterior, não `Proposals[ProjectWorkTypes]`. Agrupamentos: SAP (GASAP, delivery funcional SAP e operações integradas SAP), Full-Stack e RPA, Power Platform, AI, Analytics e MES/PSI. Outras áreas ficam como `Outras áreas (revisar)`, caminhos vazios como `Não identificado` e Sales Team separado como `Sales Team (não técnica)`. Não ocultar esses grupos dos gráficos de quantidade; eles permanecem no escopo dos cards. O KPI de torres ativas conta apenas grupos identificados com cards ativos. A quantidade não representa necessariamente o número de equipes/subtorres organizacionais. Revisar regras e AreaPath com a equipe antes da Etapa 10.

## Medidas e visuais previstos (Etapa 10)

| Elemento | Campo ou medida |
|---|---|
| Cards técnicos ativos | `[TT Cards técnicos ativos]` |
| Cards bloqueados | `[TT Cards bloqueados]` |
| Propostas impactadas | `[TT Propostas impactadas]` (vinculadas a ativos) |
| Aging médio | `[TT Aging médio (dias)]` |
| Torres ativas | `[TT Torres ativas]` |
| Cards por torre | `DimTorreTecnica[Torre técnica]`, `[TT Cards técnicos ativos]` |
| Bloqueios por torre | `[TT Cards bloqueados]`, `[TT Cards não bloqueados]`, `[TT Cards sem status de bloqueio]` (quando houver), tooltip `[TT Taxa de bloqueio]` |
| Propostas impactadas por torre | `[TT Propostas impactadas]`; o total distinto não é a soma das torres |
| Aging por torre | `[TT Aging médio (dias)]`, mediana no tooltip |
| Tabela técnica (1 linha por card) | WorkItemId, Title, WorkItemType, torre, AreaPath se necessário, State, AssignedToUserName, Blocked, `[TT Idade do card (dias)]`, `[TT IDs de propostas relacionadas]`, `[TT Clientes das propostas]` |

`TechnicalWorkItems[WorkItemId]` está oculto no modelo original. Habilitar “mostrar ocultos” na exibição de modelo ou tornar esse campo visível na Etapa 10, se necessário; não usar sumarização do ID.

## Testes manuais no Desktop

- Confirme que `_MedidasTorres` possui 19 medidas e que `DimTorreTecnica` foi carregada com uma linha por AreaPath. A relação nova é a única adicionada.
- Crie cinco cartões temporários com as medidas da tabela acima. Compare ativos com uma tabela por State: Closed e State vazio não devem contribuir.
- Em tabela por torre, inclua ativos, bloqueados, não bloqueados e sem status. Em cada contexto, ativos = soma das três categorias. Teste `Blocked` em branco; a taxa deve ficar em branco quando não há ativos.
- Filtre `WorkItemType` por Enabler e pelas variantes de demanda. Confirme que o filtro de responsável técnico usa o campo de `TechnicalWorkItems` e o comercial usa o de `Proposals`.
- Escolha um card vinculado a duas propostas: a contagem de cards deve ser 1; o número de propostas deve ser 2 se ambas válidas. Escolha uma proposta ligada a duas torres: aparece em ambas, porém total global é distinto.
- Filtre um cliente comercial; confira manualmente IDs da ponte. Nenhum card sem proposta válida nesse contexto deve entrar na medida ou na futura tabela com filtro `TT Exibir card ativo = 1`.
- Conferir `TT Cards com torre a revisar`, `TT Cards sem State`, `TT Cards sem data válida` e `TT Cards sem status de bloqueio`. Inspecionar AreaPath com grupo de revisão e confirmar classificação de negócio.
- Verificar aging de dois cards manualmente: dias desde CreatedDate até hoje; cards com múltiplos links têm peso 1 na média. Datas inválidas ficam de fora.
- Confirme que as páginas 1 e 2 mantêm o layout e resultados anteriores. A Etapa 09 não cria a terceira página, e não implementa a série temporal opcional.

## Limitações da validação

Arquivos-base verificados contra hashes Git; referências/nomes, fórmulas e estrutura do pacote inspecionados estaticamente. Não foi executado o motor DAX/Tabular nem refresh real do Power BI Desktop neste ambiente. Mapeamento e regra de State ativo são hipóteses explícitas que exigem confirmação. Nenhum dado exportado da AMS é incluído no ZIP.
