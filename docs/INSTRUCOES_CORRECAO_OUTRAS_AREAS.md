# Correção do mapeamento de Outras áreas — PBI_AMS

Base: branch main, blob da DimTorreTecnica.tmdl 873a98b030798cfff0cb371649a4a4b9c9d66001.

## Instalação
1. Salve e feche o Power BI Desktop. Faça backup ou commit das mudanças locais.
2. Extraia o ZIP na raiz PBI_AMS, mescle as pastas e substitua somente DimTorreTecnica.tmdl.
3. Abra Acompanhamento_Sales_Team/acompanhamento-sales-team.pbip e atualize os dados/modelo para recalcular a dimensão.

## Alteração
Apenas DimTorreTecnica.tmdl foi modificada. As nove categorias novas são:
- Infraestrutura
- UX
- Sustentação não SAP
- Agilidade / STA
- Experiência do Usuário e Qualidade
- Segurança da Informação
- Suporte ao Usuário
- Portfólio de Projetos
- Administrativo GPTI

Regras novas após as existentes, antes de Outras áreas (revisar). Sales Team, AreaPath vazio, classificações existentes, lineageTags, medidas, relacionamentos, Dataflow e visuais permanecem iguais. O fallback continua disponível. Nenhum card é excluído por esta alteração.

## Validação no Desktop
- Sem filtros, compare antes/depois TT Cards vinculados e TT Cards técnicos ativos: os totais devem permanecer iguais. TT Torres ativas pode aumentar conforme grupos novos com cards ativos.
- Filtre DimTorreTecnica[Status mapeamento] = Revisar e inspecione AreaPath e a contagem de cards restantes. Confira também os novos grupos e seus caminhos.
- Confira Sales Team (não técnica) e as categorias preexistentes; devem permanecer iguais.
- A medida TT Cards com torre a revisar continua incluindo Sales Team e áreas sem identificação; não confundir seu valor com apenas Outras áreas (revisar).

## Limitações e decisões
O de/para de nove categorias é provisório, baseado no agrupamento anterior e nos exemplos de caminhos recuperados. As denominações organizacionais e a classificação de áreas administrativas como identificadas precisam de confirmação; não foi possível recuperar integralmente os 30 caminhos nem acessar os dados vivos. Foram usadas correspondências de segmentos específicos, incluindo variantes de acentuação onde pertinente; não foi usada correspondência genérica de 'SAP', 'infraestrutura' ou 'qualidade'. Caminhos não previstos permanecem em Revisar. Não há garantia de zerar os 130 registros antes da validação. O arquivo original foi conferido por SHA Git; foram simulados 18 casos representativos em Python e verificada a integridade do ZIP. Não houve execução DAX nem teste no Power BI Desktop. Nenhuma mudança foi enviada ao GitHub.
