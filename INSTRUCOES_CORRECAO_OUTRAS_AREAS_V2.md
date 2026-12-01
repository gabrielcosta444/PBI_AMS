# Correção complementar — Outras áreas (PBI_AMS)

Base: DimTorreTecnica.tmdl do ZIP anterior PBI_AMS_correcao_outras_areas.zip, compatível com as categorias presentes na consulta fornecida pelo usuário. Não foi possível verificar alterações locais posteriores.

## Aplicação
1. Salve o projeto, faça backup/commit e feche o Power BI Desktop.
2. Extraia este ZIP na raiz de PBI_AMS, mescle as pastas e substitua DimTorreTecnica.tmdl. Caso tenha editado a dimensão depois do ZIP anterior, compare antes de substituir.
3. Reabra o PBIP e atualize o modelo. Nenhum script precisa ser executado.

## De/para complementar
- GGSUP / GGSUP - RT Infra e descendentes: Infraestrutura (17 cards na consulta).
- GGSUP / GRTE - Redes Telecom EndUser / GRTE - EndUser e descendentes: Infraestrutura (1 card; classificação gerencial provisória).
- GGSUP / GSCI - Cloud e Infraestrutura e descendentes: Infraestrutura (2 cards).
- GPTI Administrative: Administrativo GPTI (1 card); status Não técnica, pois não é uma torre técnica de entrega. Também aplicado aos aliases administrativos existentes.

Expectativa para o mesmo recorte: Infraestrutura 32 -> 52; Outras áreas (revisar) 21 -> 0; Administrativo GPTI 0 -> 1. Mantidas todas as demais categorias, inclusive Sales Team, a lógica de medidas, os relacionamentos, o Dataflow e os visuais. UX permanece separado de Power Platform, SAP permanece agrupado. Caminhos inéditos continuam em Outras áreas (revisar).

## Validação
Execute novamente a consulta:

```dax
EVALUATE
SUMMARIZECOLUMNS(
    'DimTorreTecnica'[Torre técnica],
    'TechnicalWorkItems'[AreaPath],
    "Quantidade de cards",
    DISTINCTCOUNT('TechnicalWorkItems'[WorkItemId])
)
ORDER BY [Torre técnica], [Quantidade de cards] DESC
```

Compare com o resultado anterior para o mesmo conjunto de dados. Confira que os 38 cards Sales Team permanecem na categoria original, que a contagem total de cards não se altera pelo mapeamento e que Administrativo GPTI aparece com status Não técnica. A medida TT Cards com torre a revisar ainda inclui áreas não técnicas, inclusive Sales Team e Administrativo GPTI; não confundir com a categoria residual Outras áreas. A medida TT Torres ativas não inclui áreas com status Não técnica. Não foram reclassificadas outras áreas administrativas já existentes, pois estão fora deste ajuste.

Validação local: simulação das regras de classificação em Python para os nove caminhos restantes, mais 18 casos de regressão (incluindo vazio e desconhecido); integridade do ZIP. Não foi executado o motor DAX nem Power BI Desktop. Nenhuma alteração foi enviada ao GitHub. A classificação gerencial precisa de validação organizacional.
