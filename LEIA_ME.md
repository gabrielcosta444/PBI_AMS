# Correção dos links DevOps (v2)

O aviso DataBoundExprWarningTypeInvalidType persistiu com as medidas. Este pacote substitui nas duas tabelas a regra de URL condicional por colunas calculadas `DevOpsUrl` do tipo string com categoria WebUrl, exibidas como ícone de link ao lado do ID original. Não altera regras de prazo, aging, cores, filtros, ordenações, partições M ou relações. As medidas anteriores de URL ficam no modelo, mas deixam de ser usadas nesses dois visuais.

## Aplicação
Feche o Power BI Desktop, extraia os arquivos na raiz do repositório PBI_AMS e rode no terminal:

    python aplicar_links_devops.py
    python aplicar_links_devops.py --aplicar

A primeira execução simula. A segunda cria backup dos quatro arquivos alterados antes de gravar. O script trabalha sobre seus arquivos locais e não sobrescreve versões completas vindas de commits antigos. Não faz push. Não inclua a pasta de backup no Git. Para desfazer, feche o Desktop e restaure os quatro arquivos do backup, mantendo seus caminhos relativos.

Reabra o PBIP, atualize o modelo, confira que DevOpsUrl em Proposals e TechnicalWorkItems é Texto e categoria URL da Web. Abra as duas páginas e clique no ícone da coluna DevOps ao lado do ID. Deve abrir o Work Item correspondente, respeitando suas permissões no DevOps. Se a URL aparecer por extenso, selecione a tabela e ative Formatar visual > Visual > Ícone de URL (ou em Valores, conforme a versão do Desktop). Confira que o alerta não aparece e que os filtros, cores e totais permanecem inalterados.

## Sem script (alternativa manual)
Crie a coluna abaixo em cada tabela (Modelagem > Nova coluna):

    DevOpsUrl = IF(ISBLANK([WorkItemId]), BLANK(), "https://dev.azure.com/tfsams/ArcelorMittal%20Sistemas/_workitems/edit/" & FORMAT([WorkItemId], "0", "en-US"))

Em Ferramentas de coluna: Tipo de dados Texto; Categoria de dados URL da Web; Não resumir. Em cada visual, desative/remova a formatação condicional URL da Web aplicada ao ID antigo; adicione DevOpsUrl aos valores após o ID, renomeie para DevOps apenas no visual e ative Ícone de URL. Não altere as regras de cor de outras colunas.

Referência Microsoft: https://learn.microsoft.com/pt-br/power-bi/create-reports/power-bi-hyperlinks-in-tables

## Validação realizada
Testes do aplicador usando as duas definições PBIR da entrega anterior e tabelas TMDL de teste: inserção da coluna, retirada da regra antiga, preservação dos filtros e ordenação, execução repetida sem duplicar campos. A execução e a renderização no Desktop não foram testadas neste ambiente.
