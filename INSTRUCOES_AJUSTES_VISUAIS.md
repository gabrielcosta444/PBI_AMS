# Ajustes visuais — bloqueios por State e propostas impactadas por torre

Base GitHub main: 8a0148798f11d4b60a675f4010dc985ebcf04d92.

## Aplicar
1. Salve suas alterações e feche o Power BI Desktop. Faça backup/commit das alterações locais.
2. Extraia o ZIP na raiz do PBI_AMS, aceitando substituir os dois visual.json. Se você editou algum desses visuais localmente depois do commit-base, compare antes de substituir.
3. Reabra o arquivo acompanhamento-sales-team.pbip.

## Mudanças
- Carteira e Gargalos: bloqueios por State, de barChart para columnChart (colunas verticais), com rótulos externos quando houver espaço. Mantidos filtro de States, modo de bloqueio, campos, ordenação, cor, tooltips e posição.
- Torres Técnicas: propostas impactadas por torre, de donutChart para pieChart (pizza), mantendo legenda, medida, tooltips, posição e ordenação.
- Nenhuma alteração em TMDL, dataflow, relacionamentos, demais visuais ou fundos. O mapeamento local de áreas (inclusive Sales Team) não é sobrescrito.

## Validar no Desktop
- Teste o seletor de modo de bloqueio e verifique as seis categorias de State e seus valores; confira rótulos, eixos e espaço do gráfico.
- Confira a pizza e a legenda; selecione uma fatia e valide a interação com os demais visuais. Uma proposta pode impactar mais de uma torre: as fatias representam associações proposta–torre, não uma partição exclusiva do total de propostas únicas.
- As posições originais foram preservadas. Se houver falta de espaço para rótulos/legenda, ajuste no Desktop.
- Validação estática: JSON e integridade ZIP. Não foi executado Power BI Desktop nem testada a renderização com dados reais.
