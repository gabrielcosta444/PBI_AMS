# Refinamentos específicos de UX/UI — Acompanhamento Vendas AMS

Base: commit e107240d7de40eabc1b90d3806a1835a9ab66ac6 (arquivos conferidos por hash de JSON normalizado/TMDL). Extraia na raiz do repositório com Power BI Desktop fechado, após backup/commit. Não requer script. Se houver mudanças locais nos mesmos arquivos, compare antes de substituir.

## Visão Geral
- Evolução: nomes Recebidas, Submetidas, Aceitas, sem alterar os cálculos ou séries originais.
- Vínculo técnico: linha separadora e rótulo/borda lilás; demais filtros comerciais permanecem inalterados.

## Carteira e Gargalos
- Permanência por State: colunas empilhadas, ordem New → Next → Triage → Planning → Build → Approval, paleta progressiva conforme prévia, seletor Qtd./% com percentual como padrão. Denominador é a soma das cinco faixas existentes (datas válidas); em cada etapa com dados, soma 100. Valores percentuais armazenados em escala 0–100 e formato dinâmico com símbolo %. Se o eixo nativo não herdar o formato dinâmico, a unidade permanece explícita no subtítulo. Não alteramos as medidas originais de faixas, nem o KPI sem avanço.
- Carteira em andamento por responsável: mesma medida do KPI e mesmas quatro etapas (Next, Triage, Planning, Build); exclui também New, não só Approval.
- Tabela: ID com formatação Web URL, dias no State antes de idade total, ordenação inicial descendente por dias no State, situação do prazo (vencido, próximo, no prazo, não informado ou não aplicável), destaque de atenção >30 e >60 dias, cabeçalho e linhas alternadas. O prazo próximo usa sete dias e as mesmas etapas do filtro rápido. O campo técnico de controle CG Exibir proposta na tabela foi retirado da exibição, mas permanece como filtro do visual. Botões rápidos levemente maiores; mantém seleção atual do repositório (Sem avanço).

## Torres Técnicas
- Propostas vinculadas por torre: barras horizontais, mesmos cálculos; uma proposta pode aparecer em várias torres, não se deve somar como total distinto.
- Tabela: ID com Web URL, aging entre primeiras colunas, destaque >30 e >60 dias, bloqueio Sim/Não/Não informado, ordenação descendente e filtro dinâmico preservados.

## Validação no Desktop
1. Abra PBIP, atualize modelo. Confira se não há erro TMDL e se novos visuais aparecem.
2. Alterne Qtd./%, compare soma das faixas com os números reais e 100% em etapas com datas válidas. Teste filtros laterais e Limpar filtros; caso limpe o seletor, o DAX retorna %.
3. Compare total do gráfico por responsável com KPI em andamento sob mesmos filtros (inclua categoria em branco se existir).
4. Teste os seis filtros rápidos, incluindo Sem avanço com 15 e 30 dias. Confira contagens e ordenação.
5. Clique nos IDs de ambas as tabelas e valide abertura do Work Item correto com sua conta DevOps. A formatação PBIR segue o padrão Web URL do PBIX antigo fornecido; caso o Desktop não retenha a propriedade, aplique pelo menu Formatação condicional > URL da Web no ID, com a medida _UX_UI[Link da proposta no DevOps] ou _UX_UI[Link do card técnico no DevOps].
6. Na tabela técnica, teste aging 10, 30 e 60 dias e bloqueio em branco. Confirme consistência com gráfico e ausência de duplicação.
7. Verifique fontes, espaçamento, legenda e rolagem no tamanho de tela habitual. As larguras de colunas são fixas para priorizar as primeiras informações e evitar que títulos longos dominem a tabela.

Validação estática: JSON, IDs/limites de canvas, referências e filtros preservados; não foi possível rodar o Power BI Desktop/TOM nem autenticar no DevOps neste ambiente. Não alteramos dataflow, relacionamentos, regras de aging nem paleta dos KPIs. A formatação condicional é visual; vermelho e laranja são faixas de atenção, não SLA novo.
