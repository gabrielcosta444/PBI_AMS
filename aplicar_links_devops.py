"""Patch local PBIP: native text URL columns + link icon; default dry run."""
from pathlib import Path
import argparse, json, re, shutil, sys, tempfile
from datetime import datetime

ROOT = Path('Acompanhamento_Sales_Team')
SM = ROOT / 'acompanhamento-sales-team.SemanticModel' / 'definition' / 'tables'
PAGES = ROOT / 'acompanhamento-sales-team.Report' / 'definition' / 'pages'
URL = 'https://dev.azure.com/tfsams/ArcelorMittal%20Sistemas/_workitems/edit/'
COLUMN = 'DevOpsUrl'
TARGETS = [
    ('Proposals', 'c7f3b2a1e4d948d6b109', 'action_table', '6b862c4e-0b09-4f6b-b5ea-6cc3bc99b2f5'),
    ('TechnicalWorkItems', 'e7d18c6a93b54f0ea821', '7587a13731ad5f8281c6', '6b862c4e-0b09-4f6b-b5ea-6cc3bc99b2f6'),
]

def require(cond, msg):
    if not cond: raise ValueError(msg)

def lit(v): return {'expr': {'Literal': {'Value': v}}}

def edit_model(raw, table, tag):
    bom = raw.startswith(b'\xef\xbb\xbf')
    s = raw.decode('utf-8-sig'); nl = '\r\n' if '\r\n' in s else '\n'
    s = s.replace('\r\n','\n')
    require(re.search(r'^table '+re.escape(table)+r'\s*$', s, re.M), f'Tabela inesperada: {table}')
    require(re.search(r'^\tcolumn WorkItemId\s*$',s,re.M), f'WorkItemId ausente: {table}')
    pattern = r'^\tcolumn '+COLUMN+r'\s*='
    if re.search(pattern,s,re.M):
        block = re.split(r'^\t(?:column |partition |measure )', s[s.index('\tcolumn '+COLUMN+' ='):], maxsplit=2, flags=re.M)[1]
        require('dataType: string' in block and 'dataCategory: WebUrl' in block and URL in block and '[WorkItemId]' in block, f'Coluna {table}[{COLUMN}] existente com outra definição; não sobrescrita.')
        return raw
    require(not re.search(r'^\tcolumn '+COLUMN+r'\b',s,re.M), f'Nome {COLUMN} já ocupado em {table}')
    anchor = f'\tpartition {table} = m'
    require(s.count(anchor)==1, f'Partição M inesperada em {table}')
    block = (f'\tcolumn {COLUMN} = IF(ISBLANK([{ "WorkItemId" }]), BLANK(), "{URL}" & FORMAT([WorkItemId], "0", "en-US"))\n'
             '\t\tdataType: string\n\t\tdataCategory: WebUrl\n'
             f'\t\tlineageTag: {tag}\n\t\tsummarizeBy: none\n\n')
    s = s.replace(anchor,block+anchor,1)
    return (b'\xef\xbb\xbf' if bom else b'') + s.replace('\n',nl).encode('utf-8')

def edit_visual(raw, table, vid):
    o=json.loads(raw.decode('utf-8-sig'))
    require(o.get('name')==vid, f'Visual inesperado: {vid}')
    v=o['visual']; require(v['visualType']=='tableEx', f'{vid} não é tableEx')
    idref=f'{table}.WorkItemId'; urlref=f'{table}.{COLUMN}'
    ps=v['query']['queryState']['Values']['projections']
    matches=[i for i,p in enumerate(ps) if p.get('queryRef')==idref]
    require(len(matches)==1, f'ID não encontrado ou duplicado em {vid}')
    if not any(p.get('queryRef')==urlref for p in ps):
        ps.insert(matches[0]+1, {'field':{'Column':{'Expression':{'SourceRef':{'Entity':table}},'Property':COLUMN}},'queryRef':urlref,'nativeQueryRef':'DevOps','displayName':'DevOps'})
    objs=v.setdefault('objects',{}); values=objs.setdefault('values',[])
    for item in values:
        if item.get('selector',{}).get('metadata')==idref:
            item.get('properties',{}).pop('webURL',None)
    values[:]=[item for item in values if item.get('properties')]
    default=next((item for item in values if not item.get('selector')),None)
    if default is None: default={'properties':{}}; values.insert(0,default)
    default['properties']['urlIcon']=lit('true')
    widths=objs.setdefault('columnWidth',[])
    if not any(w.get('selector',{}).get('metadata')==urlref for w in widths):
        widths.append({'properties':{'value':lit('65D')},'selector':{'metadata':urlref}})
    # Defensive: leave no old invalid URL binding on the ID.
    require(not any('webURL' in x.get('properties',{}) and x.get('selector',{}).get('metadata')==idref for x in values),'Regra antiga permaneceu')
    return (json.dumps(o,ensure_ascii=False,indent=2)+'\n').encode('utf-8')

def plan(root):
    result={}
    for table,pg,vid,tag in TARGETS:
        path=root/SM/(table+'.tmdl'); raw=path.read_bytes(); result[path]=(raw,edit_model(raw,table,tag))
        path=root/PAGES/pg/'visuals'/vid/'visual.json'; raw=path.read_bytes(); result[path]=(raw,edit_visual(raw,table,vid))
    return {p:(a,b) for p,(a,b) in result.items() if a!=b}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--aplicar',action='store_true'); parser.add_argument('--raiz',type=Path,default=Path.cwd()); args=parser.parse_args()
    root=args.raiz.resolve()
    try:
        changes=plan(root)
        if not changes: print('Nenhuma alteração necessária.'); return 0
        for p in changes: print('Modificar:',p.relative_to(root))
        if not args.aplicar: print('Simulação concluída. Nenhum arquivo modificado. Use --aplicar para executar.'); return 0
        backup=root/('backup_links_devops_'+datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
        for p,(old,new) in changes.items():
            dest=backup/p.relative_to(root); dest.parent.mkdir(parents=True,exist_ok=True); dest.write_bytes(old)
        # Ensure the project was not changed after planning.
        for p,(old,new) in changes.items(): require(p.read_bytes()==old,f'Arquivo mudou durante execução: {p}')
        written=[]
        try:
            for p,(old,new) in changes.items():
                with tempfile.NamedTemporaryFile(dir=p.parent,delete=False) as f: f.write(new); tmp=Path(f.name)
                try: tmp.replace(p); written.append(p)
                finally: tmp.unlink(missing_ok=True)
        except Exception:
            for p in written: shutil.copy2(backup/p.relative_to(root),p)
            raise
        print('Alterações aplicadas. Backup:',backup)
        return 0
    except (OSError,ValueError,KeyError,TypeError) as e:
        print('ERRO:',e,file=sys.stderr); return 1

if __name__=='__main__': sys.exit(main())
