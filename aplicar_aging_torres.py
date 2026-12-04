# -*- coding: utf-8 -*-
"""Patch incremental local do PBIP; Python 3.9+ (somente biblioteca padrão)."""
import argparse, copy, datetime, json, re, shutil, subprocess, sys, uuid
from pathlib import Path

NEW_FLOW='f64af376-3174-4dc4-90a4-afc3ec72cd16'
PROJECT='Acompanhamento_Sales_Team'
BASE='acompanhamento-sales-team'
PAGE='e7d18c6a93b54f0ea821'
TABLES=['Proposals','TechnicalWorkItems','ProposalTechnicalLinks','ProposalDependencyTypes','ProposalStateHistory','CardFields']
PREVIEW='b5a8a4ba1def2aa0f64e 4918d519b9959b53143d 6a501f7af534da3de7e7 9f591dad1b6debe8578f 979c65d7dc3a2a9cc842 e7553e09394dc58b86cc a7fefb97c5e53a8948ca dbce9b3d640d43edb46c f755de9858b398c808ed 479dae6ad429d408621f 258496e7e927738f41b7 b08a0d352edef002f6f6 2ad153a8e8fca432245c 9ac24a7a589f9ac5c98d bbf3c0dff5afb570ab03 b3ce01e341233c25dff4 ea7d28213482a671d979 c4fbe2aa636fe56bc958 248cc33272e372bb102c 16c17a6ea58b281b9daa 394142f2753f7cfff23b 144f2b52c06f58ea15b6 699b47d517e9bd6ae176 8ca622b2db4015fc6551'.split()
KPI=['e9a909f3ba4b5e6884bd','171916c900f758f78492','bc8b9cd7874d56dcafee','662e61f6ef6f551b81d1','ce44bb46c4405930bdcf']
GRAPH='6d03a2b4a107570f84b5'; SLICER='d98b57eea9474ff1a271'; AGE='002d2fc23ffb57c6a5b0'; TAB='7587a13731ad5f8281c6'
STATE_SLICER='e26569e5982f5b16ba98'

def uid(s): return str(uuid.uuid5(uuid.NAMESPACE_URL,'PBI_AMS/TT/v64/'+s))
def lit(x): return {'expr':{'Literal':{'Value':x}}}
def field(entity, prop, typ='Measure'):
    return {typ:{'Expression':{'SourceRef':{'Entity':entity}},'Property':prop}}
def proj(entity, prop, typ='Measure', name=None):
    d={'field':field(entity,prop,typ),'queryRef':entity+'.'+prop,'nativeQueryRef':name or prop}
    if name: d['displayName']=name
    if typ=='Column': d['active']=True
    return d

def title(o,s): o['visual']['visualContainerObjects']['title'][0]['properties']['text']=lit("'"+s+"'")
def subtitle(o,s):
    c=o['visual']['visualContainerObjects']; p=c.get('subTitle',[{'properties':{}}])[0]['properties']; p.update(show=lit('true'),text=lit("'"+s+"'")); c['subTitle']=[{'properties':p}]

def measure_ref(s): return field('_MedidasTorres',s)

def replace_measure(s,name,expression,comment=None):
    # Keep original lineage, formats, display folder, etc. Replace formula only.
    pat=r"(?m)^\tmeasure '"+re.escape(name)+r"' =[^\n]*\n(?:\t{3}[^\n]*\n)*"
    m=re.search(pat,s)
    if not m: raise ValueError('Medida não encontrada: '+name)
    body="\tmeasure '"+name+"' =\n"+''.join('\t\t\t'+l+'\n' for l in expression.strip().splitlines())
    start=m.start()
    if comment:
        prev=s[:start].rfind('\n',0,start-1)+1
        if s[prev:start].lstrip().startswith('///'): start=prev
        body='\t/// '+comment+'\n'+body
    return s[:start]+body+s[m.end():]

def add_measure(s,name,expression,fmt='#,0',folder='Indicadores',comment=''):
    if re.search(r"(?m)^\tmeasure '"+re.escape(name)+r"' =",s): raise ValueError('Medida já existe: '+name)
    pos=s.index('\n\tcolumn Placeholder')
    b='\n'+ ('\t/// '+comment+'\n' if comment else '')+"\tmeasure '"+name+"' =\n"+''.join('\t\t\t'+l+'\n' for l in expression.strip().splitlines())
    if fmt: b+='\t\tformatString: '+fmt+'\n'
    b+="\t\tdisplayFolder: '"+folder+"'\n\t\tlineageTag: "+uid(name)+'\n'
    return s[:pos]+b+s[pos:]

SCOPE='''KEEPFILTERS('Proposals'[State] = "Build"),
KEEPFILTERS('Proposals'[CurrentBoardColumn] = "Technical Proposal"),
KEEPFILTERS('DimTorreTecnica'[Status mapeamento] <> "Não técnica")'''
IDS=f'''CALCULATETABLE(
    FILTER(VALUES('ProposalTechnicalLinks'[ProposalId]), NOT ISBLANK('ProposalTechnicalLinks'[ProposalId])),
    REMOVEFILTERS('Calendario'),
    KEEPFILTERS('Proposals'[WorkItemType] = "Proposal"),
    KEEPFILTERS(NOT ('Proposals'[ReasonforDiscarded] IN {{"Duplicate Proposal", "Incorrect Demand Creation"}})),
    KEEPFILTERS('TechnicalWorkItems'[WorkItemType] IN {{"Enabler", "Demanda", "Demand"}}),
    KEEPFILTERS(NOT ISBLANK('ProposalTechnicalLinks'[TechnicalWorkItemId])),
    {SCOPE}
)'''

def update_measures(s):
    for name,base,comment in [('TT Cards técnicos ativos','TT Cards vinculados','Cards distintos vinculados a propostas em Build / Technical Proposal; independe do State técnico.'),('TT Propostas impactadas','TT Propostas vinculadas','Propostas distintas em Technical Proposal com vínculo técnico; não implica impacto causal.')]:
        s=replace_measure(s,name,f'CALCULATE(\n    [{base}],\n    {SCOPE}\n)',comment)
    s=replace_measure(s,'TT Idade do card (dias)',f'''VAR IdsPropostas = {IDS}
VAR DataMaisAntiga =
    CALCULATE(
        MIN('Proposals'[DataEntradaTechnicalProposal]),
        REMOVEFILTERS('Calendario'),
        KEEPFILTERS(TREATAS(IdsPropostas, 'Proposals'[WorkItemId])),
        KEEPFILTERS(NOT ISBLANK('Proposals'[DataEntradaTechnicalProposal])),
        KEEPFILTERS('Proposals'[DataEntradaTechnicalProposal] < TODAY() + 1)
    )
RETURN
    IF(HASONEVALUE('TechnicalWorkItems'[WorkItemId]) && NOT ISBLANK(DataMaisAntiga),
        DATEDIFF(INT(DataMaisAntiga), TODAY(), DAY), BLANK())''','Aging comercial herdado: maior tempo desde entrada em Build das propostas elegíveis vinculadas.')
    # Existing average/median iterate distinct TechnicalWorkItems and call TT Idade do card. Keep expressions.
    for n in ['TT Aging médio (dias)','TT Aging mediano (dias)']:
        s=re.sub(r"(?m)^\t/// [^\n]*\n(?=\tmeasure '"+re.escape(n)+r"' =)", '\t/// Aging herdado da Proposal, por card técnico distinto; datas ausentes não entram no cálculo.\n',s)
    s=replace_measure(s,'TT Cards sem data válida','''COALESCE(
    COUNTROWS(FILTER(VALUES('TechnicalWorkItems'[WorkItemId]),
        [TT Cards técnicos ativos] > 0 && ISBLANK([TT Idade do card (dias)]))), 0)''','Cards em acompanhamento sem data válida de entrada em Build em nenhuma proposta elegível.')
    s=replace_measure(s,'TT IDs de propostas relacionadas',f'''VAR IdsPropostas = {IDS}
RETURN IF(HASONEVALUE('TechnicalWorkItems'[WorkItemId]),
    CONCATENATEX(IdsPropostas, 'ProposalTechnicalLinks'[ProposalId], ", ", 'ProposalTechnicalLinks'[ProposalId], ASC), BLANK())''','IDs distintos somente de propostas elegíveis vinculadas ao card.')
    s=replace_measure(s,'TT Clientes das propostas',f'''VAR IdsPropostas = {IDS}
VAR Clientes = CALCULATETABLE(
    FILTER(VALUES('Proposals'[AMSClient]), NOT ISBLANK('Proposals'[AMSClient])),
    REMOVEFILTERS('Calendario'),
    KEEPFILTERS(TREATAS(IdsPropostas, 'Proposals'[WorkItemId]))
)
RETURN IF(HASONEVALUE('TechnicalWorkItems'[WorkItemId]),
    CONCATENATEX(Clientes, 'Proposals'[AMSClient], ", ", 'Proposals'[AMSClient], ASC), BLANK())''','Clientes distintos das propostas elegíveis relacionadas.')
    s=add_measure(s,'TT Limite aging (dias)',"SELECTEDVALUE('LimiteAgingTorres'[Dias], 30)",folder='Apoio')
    s=add_measure(s,'TT Cards acima do limite', '''VAR Limite = [TT Limite aging (dias)]
RETURN COALESCE(COUNTROWS(
    FILTER(VALUES('TechnicalWorkItems'[WorkItemId]),
        VAR Dias = [TT Idade do card (dias)]
        RETURN [TT Cards técnicos ativos] > 0 && NOT ISBLANK(Dias) && Dias > Limite
    )), 0)''',folder='Gráficos',comment='Contagem distinta de cards com aging herdado estritamente maior que o limite escolhido.')
    s=add_measure(s,'TT Título limite aging','"Cards com aging > " & FORMAT([TT Limite aging (dias)], "0") & " dias"',fmt=None,folder='Apoio')
    return s

def update_proposals(s):
    pos=s.index('\n\tpartition Proposals =')
    extra=''
    if not re.search(r'(?m)^\tcolumn (?:CurrentBoardColumn|\'CurrentBoardColumn\')\s*$',s):
        extra+='\n\tcolumn CurrentBoardColumn\n\t\tdataType: string\n\t\tlineageTag: '+uid('CurrentBoardColumn')+'\n\t\tsummarizeBy: none\n\t\tsourceColumn: CurrentBoardColumn\n'
    if 'column DataEntradaTechnicalProposal' in s: raise ValueError('Coluna de aging já existe; não aplicar em duplicidade.')
    extra+='''
	/// Aproximação: entrada no período vigente de Build, somente na coluna atual Technical Proposal.
	column DataEntradaTechnicalProposal =
			IF(
			    'Proposals'[State] = "Build" && 'Proposals'[CurrentBoardColumn] = "Technical Proposal",
			    MAXX(
			        FILTER(RELATEDTABLE('ProposalStateHistory'),
			            'ProposalStateHistory'[State] = "Build" && 'ProposalStateHistory'[EmAndamento] = TRUE()),
			        'ProposalStateHistory'[DataEntrada]
			    ), BLANK()
			)
		dataType: dateTime
		formatString: General Date
		summarizeBy: none
		lineageTag: '''+uid('DataEntradaTechnicalProposal')+'\n'
    return s[:pos]+extra+s[pos:]

PARAM='''/// Parâmetro desconectado; afeta somente o gráfico de aging acima do limite.
table LimiteAgingTorres
	lineageTag: '''+uid('LimiteAgingTorres')+'''

	column Dias
		dataType: int64
		formatString: 0
		lineageTag: '''+uid('LimiteAgingTorres.Dias')+'''
		summarizeBy: none
		sourceColumn: [Value]

	partition LimiteAgingTorres = calculated
		mode: import
		source = GENERATESERIES(0, 365, 1)
'''

def build(root):
    project=root/PROJECT
    sem=project/(BASE+'.SemanticModel')/'definition'; tab=sem/'tables'; page=project/(BASE+'.Report')/'definition'/'pages'/PAGE; vis=page/'visuals'
    assert sem.is_dir() and vis.is_dir(), 'Execute na raiz do repositório PBI_AMS.'
    def read(p): return p.read_text(encoding='utf-8-sig')
    for t in TABLES:
        if NEW_FLOW not in read(tab/(t+'.tmdl')): raise ValueError(t+': não aponta para o dataflow v6.4; salve o PBIP após Fechar e Aplicar.')
    changes={}; deletes=set()
    def put(p,s): changes[p]=s.encode('utf-8')
    def save(o): put(vis/o['name']/'visual.json',json.dumps(o,ensure_ascii=False,indent=2)+'\n')
    def load(i,typ=None):
        p=vis/i/'visual.json'; o=json.loads(read(p)); assert o['name']==i
        if typ and o['visual']['visualType']!=typ: raise ValueError('Visual inesperado: '+i)
        return o
    p=tab/'Proposals.tmdl';put(p,update_proposals(read(p)))
    p=tab/'_MedidasTorres.tmdl';put(p,update_measures(read(p)))
    p=sem/'model.tmdl';s=read(p)
    if 'ref table LimiteAgingTorres' in s or (tab/'LimiteAgingTorres.tmdl').exists(): raise ValueError('Parâmetro já existe.')
    if 'ref cultureInfo' not in s: raise ValueError('model.tmdl inesperado')
    put(p,s.replace('ref cultureInfo','ref table LimiteAgingTorres\n\nref cultureInfo',1));put(tab/'LimiteAgingTorres.tmdl',PARAM)
    # Five KPIs, same IDs. Retired KPI hidden (avoid overwriting/deleting other objects).
    for i,(id,label) in enumerate(zip(KPI,['Cards em acompanhamento','Cards bloqueados','Propostas impactadas','Aging médio (dias)','Torres ativas'])):
        o=load(id,'card');o.pop('isHidden',None);o['position'].update(x=307+320*i,width=307 if i==4 else 305);title(o,label);save(o)
    o=load('c8d1ef5a6b9e40c288a1','card');o['isHidden']=True;save(o)
    # Functional threshold chart, using original chart ID and native bar visual.
    o=load(GRAPH);o.pop('isHidden',None);v=o['visual'];v['visualType']='barChart';v['query']['queryState']={'Category':{'projections':[proj('DimTorreTecnica','Torre técnica','Column')]},'Y':{'projections':[proj('_MedidasTorres','TT Cards acima do limite',name='Cards')]},'Tooltips':{'projections':[proj('_MedidasTorres','TT Cards técnicos ativos'),proj('_MedidasTorres','TT Aging médio (dias)'),proj('_MedidasTorres','TT Cards sem data válida')]}}
    v['query']['sortDefinition']={'sort':[{'field':measure_ref('TT Cards acima do limite'),'direction':'Descending'}],'isDefaultSort':False};v['visualContainerObjects']['title'][0]['properties']['text']={'expr':measure_ref('TT Título limite aging')};v['objects']['categoryAxis'][0]['properties']['fontSize']=lit('11L');v['visualContainerObjects']['padding'][0]['properties']['top']=lit('10D')
    # Keep graph height; place slicer on header at right, clear subtitle for space.
    v['visualContainerObjects'].get('subTitle',[{'properties':{}}])[0]['properties']['show']=lit('false');save(o)
    o=load(AGE,'barChart');title(o,'Aging médio por torre');subtitle(o,'Dias desde entrada da proposta em Build');save(o)
    o=load(TAB,'tableEx');title(o,'Cards técnicos em acompanhamento');subtitle(o,'Aging comercial · propostas em Technical Proposal');q=o['visual']['query']['queryState']['Values']['projections'];q[:]=[x for x in q if x.get('queryRef')!='TechnicalWorkItems.State']
    for x in q:
        if x.get('queryRef')=='_MedidasTorres.TT Idade do card (dias)': x.update(nativeQueryRef='Aging (dias)',displayName='Aging (dias)')
    save(o)
    # Move the remaining sidebar filter triplets up by one slot; remove unreliable State filter.
    template=load(STATE_SLICER,'slicer');
    for id in [STATE_SLICER,'0721a722a4a5bc46e6c9','8e2e7d4621696bca55bf']:
        o=load(id);deletes.add(vis/id/'visual.json')
    for id in '5baba3b9c4a55f7baf5b ec57217b4304bd3040df b55ade7e03b550c8fbc6 7d04f3bad02c591799c2 88649b367484181b7adc 6dd127143d4aebbbb4b5 7c16a941fba656d09b4a 49b9d859facedf6b14b1 79d55dc4f61b5987db8e a73ba4adb5a75da1bf1f 2a0e2eb46454232d450a f1aca84e6d5bd5fa77e7'.split():
        o=load(id);o['position']['y']-=93;save(o)
    # Native single-select dropdown in the header. 30 days selected, fallback after ClearAllSlicers.
    o=copy.deepcopy(template);o['name']=SLICER;o.pop('isHidden',None);o.pop('filterConfig',None);o['position']={'x':908,'y':495,'z':34000,'width':170,'height':36,'tabOrder':34000};v=o['visual'];v['query']={'queryState':{'Values':{'projections':[proj('LimiteAgingTorres','Dias','Column')]}}};v['objects']['selection'][0]['properties']['singleSelect']=lit('true');v['objects']['general']=[{'properties':{'filter':{'filter':{'Version':2,'From':[{'Name':'l','Entity':'LimiteAgingTorres','Type':0}],'Where':[{'Condition':{'In':{'Expressions':[{'Column':{'Expression':{'SourceRef':{'Source':'l'}},'Property':'Dias'}}],'Values':[[{'Literal':{'Value':'30L'}}]]}}}]}}}}];v['visualContainerObjects']['background'][0]['properties']['show']=lit('true');v['visualContainerObjects']['title'][0]['properties']['show']=lit('false');save(o)
    # Hide nontechnical areas at page level using filter context; DAX also explicitly excludes them.
    p=page/'page.json';o=json.loads(read(p));f=o.setdefault('filterConfig',{}).setdefault('filters',[])
    # Reuse existing page filters; add only if no equivalent filter already present.
    if not any(x.get('field')==field('DimTorreTecnica','Status mapeamento','Column') for x in f):
        f.append({'name':'8461b09b0ec84a6294d4','field':field('DimTorreTecnica','Status mapeamento','Column'),'type':'Categorical','filter':{'Version':2,'From':[{'Name':'d','Entity':'DimTorreTecnica','Type':0}],'Where':[{'Condition':{'Not':{'Expression':{'In':{'Expressions':[{'Column':{'Expression':{'SourceRef':{'Source':'d'}},'Property':'Status mapeamento'}}],'Values':[[{'Literal':{'Value':"'Não técnica'"}}]]}}}}}]}})
        put(p,json.dumps(o,ensure_ascii=False,indent=2)+'\n')
    # Remove only known static demo objects from earlier ZIP, if installed.
    for id in PREVIEW:
        p=vis/id/'visual.json'
        if p.exists():
            o=load(id)
            if o['visual']['visualType'] not in ('shape','textbox'): raise ValueError('Objeto da prévia foi modificado: '+id)
            deletes.add(p)
    # No unrelated pages, query partitions, relationships, or source definitions changed.
    return changes,deletes

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--root',default='.',help='Raiz do repositório');ap.add_argument('--aplicar',action='store_true',help='Sem esta opção, apenas lista mudanças');a=ap.parse_args();root=Path(a.root).resolve()
    if (root/'.git').exists():
        for args in [['log','-1','--oneline'],['status','--short']]:
            try: subprocess.run(['git','-C',str(root),*args],check=False)
            except FileNotFoundError: pass
    changes,deletes=build(root)
    print('\nArquivos a gravar:');[print(' +',p.relative_to(root)) for p in sorted(changes)]
    print('\nArquivos a retirar:');[print(' -',p.relative_to(root)) for p in sorted(deletes)]
    if not a.aplicar: print('\nSimulação concluída; nenhuma alteração gravada. Use --aplicar com o Power BI Desktop fechado.');return
    backup=root.parent/(root.name+'_backup_aging_'+datetime.datetime.now().strftime('%Y%m%d_%H%M%S_%f'));backup.mkdir()
    manifest=[]
    for p in sorted(set(changes)|deletes):
        rel=p.relative_to(root);manifest.append({'path':str(rel),'existed':p.exists()})
        if p.exists(): dest=backup/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest)
    (backup/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    try:
        for p,b in changes.items(): p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
        for p in deletes:
            p.unlink()
            if not any(p.parent.iterdir()): p.parent.rmdir()
    except Exception:
        for item in manifest:
            p=root/item['path']
            if item['existed']: p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(backup/item['path'],p)
            elif p.exists(): p.unlink()
        raise
    print('\nAplicado. Backup:',backup,'\nAbra o PBIP, atualize e confira o README. Nenhum commit/push realizado.')

if __name__=='__main__':
    try: main()
    except Exception as e: print('INTERROMPIDO:',e,file=sys.stderr);sys.exit(1)
