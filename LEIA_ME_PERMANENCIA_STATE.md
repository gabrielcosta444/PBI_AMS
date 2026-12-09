# Ajustes finais — Permanência por State

Este pacote aplica apenas os ajustes solicitados no gráfico **Permanência por State** da página **Carteira e gargalos**:

1. Remove a visualização/seletor **Qtd.** e deixa apenas **%**.
2. Mantém o gráfico em **barras horizontais**.
3. Mantém a ordem dos states como estava antes: **Approval → Build → Planning → Triage → Next → New**.
4. Remove da caixa de informações (tooltip):
   - **Propostas acima de 60 dias no State atual**
   - **Ordem da etapa**
5. Não reintroduz subtítulos removidos manualmente.

## Arquivos incluídos
- `.../visuals/aging_state/visual.json`
- `.../visuals/f5eecfa24714462a9b06/visual.json`
- `.../tables/ModoPermanencia.tmdl`

## Como aplicar
1. Feche o Power BI Desktop.
2. Extraia o conteúdo do ZIP na raiz do projeto PBIP, preservando a estrutura de pastas.
3. Reabra o projeto no Power BI Desktop.
4. Valide o gráfico na página **Carteira e gargalos**.
