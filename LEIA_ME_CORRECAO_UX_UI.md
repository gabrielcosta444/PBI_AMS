# Correção incremental — UX/UI

Aplicar após o pacote PBI_AMS_melhorias_ux_ui_gerais.zip. Feche o Power BI Desktop e extraia na raiz do repositório, substituindo os arquivos. Faça backup ou commit antes.

- Remove os dois formatString vazios e o atributo de categoria dispensável para medidas de URL; mantém as medidas auxiliares.
- Registra _UX_UI no model.tmdl; mantém as tabelas do modelo anterior, inclusive LimiteSemAvanco e LimiteAgingTorres.
- Substitui NOW() pela referência persistida da extração do histórico (ProposalStateHistory[DataReferencia]), independente dos filtros; não é o horário exato de conclusão da atualização do modelo.
- Restaura o gráfico de carteira por State em colunas, a ordenação e o filtro das etapas, o gráfico de aging por limite com título e medida dinâmicos, e as posições/camadas dos gráficos e rótulos técnicos conforme o commit 0ff177c2a6a5f772d2e5c2fd5ce5072cbb65cd37.
- Oculta o rótulo obsoleto State técnico que foi reintroduzido pelo pacote anterior.
- Mantém o estilo geral e as cores das séries existentes. Não altera o dataflow, as medidas de aging ou as relações.

Validação: abrir o PBIP, atualizar e conferir os seletores (aging técnico e sem avanço), a ordem dos States, a tabela e os filtros laterais. Os IDs e a navegação ainda exigem configuração de interação. Validação estática de JSON e sintaxe pontual, não executada no Power BI Desktop.
