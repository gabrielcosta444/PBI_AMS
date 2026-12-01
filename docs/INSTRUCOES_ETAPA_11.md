# Etapa 11 — Padronização visual e ordenação de States

Base conferida no GitHub: `10c414b88d6c22228fe515182fb68935a42b860b`.

## Instalação

1. Salve e feche o Power BI Desktop. Faça um commit/backup das alterações locais.
2. Extraia este ZIP na raiz de PBI_AMS e confirme a substituição dos arquivos.
3. Reabra acompanhamento-sales-team.pbip. Nenhum script, exclusão ou atualização do Dataflow é necessário.

## Alterações

- Visão Geral: fundo PNG com a barra lateral e cabeçalho do padrão das outras páginas. Cinco segmentadores mantêm seus campos, seleção múltipla e seleção de todos. Botão Limpar filtros conserva a ação ClearAllSlicers. Os cartões e quatro gráficos existentes mantêm posição e configuração.
- Carteira e Gargalos: remover ícone de informação do SVG. O gráfico de idade usa MIN(Proposals[OrdemState]) nos tooltips, ordenado decrescentemente. Continua restrito a New, Next, Triage, Planning, Build e Approval. A ordenação não altera o modelo e não cria dependência circular.
- Torres Técnicas: remover CARTEIRA TÉCNICA ATUAL do SVG.

## Teste no Desktop

- Confira os três cabeçalhos e o alinhamento dos cinco filtros da Visão Geral; selecione e limpe um filtro e valide os indicadores.
- O gráfico de idade deve exibir Approval, Build, Planning, Triage, Next e New de cima para baixo (os States sem dados podem não aparecer). Se o visual ignorar o sortDefinition, selecione o gráfico e em Mais opções > Classificar eixo escolha Ordem da etapa (Mín. de OrdemState), decrescente. A informação adicional pode aparecer no tooltip. Se necessário, habilite o cabeçalho do visual temporariamente.
- Verifique que os seis filtros rápidos de Carteira e a tabela de Torres continuam funcionando.

## Limites

As molduras e títulos dos blocos continuam no fundo: apenas os visuais nativos podem ser redimensionados de forma independente. Não foram modificados TMDL, relações, Dataflow ou cálculos. Os fundos originais foram comparados por hash com o commit consultado; os JSONs foram verificados estruturalmente. A validação no Desktop e a aceitação da ordenação por campo auxiliar nos tooltips ainda são necessárias.
