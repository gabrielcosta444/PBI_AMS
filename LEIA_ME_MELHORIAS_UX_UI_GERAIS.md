# Pacote — melhorias gerais de UX/UI (3 páginas)

Este pacote aplica a rodada final de refinamentos gerais de UX/UI nas três páginas do relatório **Acompanhamento Vendas AMS**, conforme solicitado.

## O que foi incluído

### 1) Padronização visual geral
- Padronização dos títulos das páginas (fonte/tamanho/alinhamento).
- Inclusão de uma faixa textual de navegação no cabeçalho, mostrando as 3 páginas e destacando a página atual.
- Padronização dos rótulos da lateral de filtros, inspirada no relatório antigo:
  - rótulos em laranja;
  - título **FILTROS** destacado;
  - linha divisória laranja.

### 2) Legibilidade dos gráficos
- Ajuste padronizado de fonte em eixos, legendas e rótulos.
- Uniformização da posição da legenda no topo quando aplicável.
- Melhora de contraste dos textos secundários.

### 3) Tabelas mais organizadas
- Aumento do espaçamento entre linhas.
- Padronização de fonte em cabeçalhos e valores.
- Reordenação das colunas:
  - **Carteira e Gargalos**: `Work Item ID`, `Título`, `State`, `Responsável`, `Dias no State`, `Idade (dias)`, `Prazo`, `Cliente`, `Dependência`, `Externo?`, `Interno?`.
  - **Torres Técnicas**: `ID do card`, `Título`, `Torre`, `Aging (dias)`, `Tipo`, `Responsável`, `Bloqueado?`, `Propostas relacionadas`, `Cliente(s)`.

### 4) Última atualização visível
- Nova tabela auxiliar `_UX_UI` com a medida **Última atualização do relatório**.
- Novo card de **Última atualização** adicionado às 3 páginas.

### 5) Preparação para links de Work Items no DevOps
Foram adicionadas duas medidas auxiliares:
- `_UX_UI[Link da proposta no DevOps]`
- `_UX_UI[Link do card técnico no DevOps]`

> Observação: o pacote já deixa as medidas prontas. Se você quiser transformar a coluna de ID em link clicável com ícone, aplique manualmente a **formatação condicional de URL da Web** na coluna de ID usando essas medidas como base.

## Observações importantes
- **Não** foi feita a padronização de cores dos indicadores KPI, conforme solicitado.
- A navegação entre páginas foi melhorada visualmente no cabeçalho. Se você quiser, em uma próxima rodada eu posso transformar isso em **botões clicáveis de navegação**.
- Como este pacote é incremental, ele foi montado para ser sobreposto ao projeto PBIR existente.

## Arquivos alterados
- `model.tmdl`
- nova tabela `_UX_UI.tmdl`
- visuais de título/cabeçalho
- visuais de rótulos da lateral
- gráficos principais das 3 páginas
- tabelas principais das páginas Carteira e Gargalos / Torres Técnicas
- novos cards de última atualização

