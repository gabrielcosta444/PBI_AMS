#!/usr/bin/env python3
"""Ajuste incremental do PBIP: ordenação de State sem dependência circular."""
import argparse
import copy
import datetime
import difflib
import json
from pathlib import Path
import re
import shutil
import sys

BASE = Path('Acompanhamento_Sales_Team')
SEM = BASE / 'acompanhamento-sales-team.SemanticModel' / 'definition' / 'tables'
VIS = BASE / 'acompanhamento-sales-team.Report' / 'definition' / 'pages' / 'c7f3b2a1e4d948d6b109' / 'visuals' / 'aging_state' / 'visual.json'
OLD_ORDER = '\tcolumn OrdemState = SWITCH([State], "New", 1, "Next", 2, "Triage", 3, "Planning", 4, "Build", 5, "Approval", 6, "Closed", 7, 99)'
M_OLD = '\t\t\t\t    Proposals = Dataflow{[entity="Proposals", version=""]}[Data]\n\t\t\t\tin\n\t\t\t\t    Proposals'
M_NEW = '''\t\t\t\t    Proposals = Dataflow{[entity="Proposals", version=""]}[Data],
\t\t\t\t    OrdemPorState = [NEW=1, NEXT=2, TRIAGE=3, PLANNING=4, BUILD=5, APPROVAL=6, CLOSED=7],
\t\t\t\t    ComOrdemState = Table.AddColumn(
\t\t\t\t        Proposals, "OrdemState",
\t\t\t\t        each if [State] = null then 99 else Record.FieldOrDefault(OrdemPorState, Text.Upper(Text.From([State]), "en-US"), 99),
\t\t\t\t        Int64.Type
\t\t\t\t    )
\t\t\t\tin
\t\t\t\t    ComOrdemState'''
OLD_REMOVE = "REMOVEFILTERS('Proposals'[State])"
NEW_REMOVE = "REMOVEFILTERS('Proposals'[State], 'Proposals'[OrdemState])"


def replace_once(s, old, new, label):
    if s.count(old) != 1:
        raise ValueError(f'{label}: trecho esperado não encontrado uma única vez. Nenhum arquivo será alterado.')
    return s.replace(old, new, 1)


def proposals(s):
    if OLD_ORDER not in s and M_NEW in s and '\t\tsortByColumn: OrdemState' in s:
        if not re.search(r'(?m)^\tcolumn OrdemState\n(?:\t\t[^\n]*\n)*\t\tsourceColumn: OrdemState\n', s):
            raise ValueError('OrdemState já modificada, mas sem sourceColumn esperado.')
        return s
    if '\t\tsortByColumn: OrdemState' in s:
        raise ValueError('Classificação por OrdemState já existe; verificar a definição antes de aplicar.')
    s = replace_once(s, '\tcolumn State\n\t\tdataType: string\n', '\tcolumn State\n\t\tdataType: string\n\t\tsortByColumn: OrdemState\n', 'State')
    s = replace_once(s, OLD_ORDER, '\tcolumn OrdemState', 'Coluna OrdemState')
    # Preserva metadados e lineageTag da coluna, mudando somente a origem.
    start = s.index('\tcolumn OrdemState\n')
    end = s.index('\n\tcolumn ', start + 1)
    block = s[start:end]
    if 'sourceColumn:' in block:
        raise ValueError('OrdemState já possui coluna de origem inesperada.')
    block = replace_once(block, '\t\tsummarizeBy: none\n', '\t\tsummarizeBy: none\n\t\tsourceColumn: OrdemState\n', 'Mapeamento OrdemState')
    s = s[:start] + block + s[end:]
    s = replace_once(s, M_OLD, M_NEW, 'Partição M de Proposals')
    return s


def measures(s):
    # A classificação por coluna pode incluir a chave de ordem no contexto do eixo.
    # Removemos ambas no denominador, preservando a participação por State.
    marker = "\tmeasure 'Carteira atual (% por State)' ="
    if s.count(marker) != 1:
        raise ValueError('Medida de percentual da carteira não encontrada uma única vez.')
    start = s.index(marker)
    next_object = re.search(r'\n\t(?:measure |column |partition |///)', s[start+1:])
    end = start+1+next_object.start() if next_object else len(s)
    block = s[start:end]
    if NEW_REMOVE in block and OLD_REMOVE not in block:
        return s
    new_block = replace_once(block, OLD_REMOVE, NEW_REMOVE, 'Denominador de carteira por State')
    return s[:start]+new_block+s[end:]


def visual(s):
    o = json.loads(s)
    v = o['visual']
    if o.get('name') != 'aging_state' or v.get('visualType') != 'barChart':
        raise ValueError('O visual não é o gráfico de permanência horizontal esperado.')
    q = v['query']
    category = q['queryState']['Category']['projections']
    expected = {'Column': {'Expression': {'SourceRef': {'Entity': 'Proposals'}}, 'Property': 'State'}}
    if len(category) != 1 or category[0]['field'] != expected:
        raise ValueError('Eixo State inesperado.')
    if len(q['queryState']['Y']['projections']) != 5:
        raise ValueError('O gráfico não possui as cinco faixas esperadas.')
    if any('OrdemState' in json.dumps(p) for p in q['queryState'].get('Tooltips', {}).get('projections', [])):
        raise ValueError('Tooltip diferente da versão atual; verificar antes de aplicar.')
    old = copy.deepcopy(o)
    q['sortDefinition'] = {'sort': [{'field': expected, 'direction': 'Descending'}], 'isDefaultSort': False}
    return s if o == old else json.dumps(o, indent=2, ensure_ascii=False) + '\n'


def read_text(p):
    raw = p.read_bytes()
    bom = raw.startswith(b'\xef\xbb\xbf')
    content = raw.decode('utf-8-sig')
    newline = '\r\n' if '\r\n' in content else '\n'
    return content.replace('\r\n','\n'), newline, bom, raw


def encode(s, newline, bom):
    return (b'\xef\xbb\xbf' if bom else b'') + s.replace('\n', newline).encode('utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--aplicar', action='store_true', help='Aplica alterações. Sem esta opção, apenas simula.')
    parser.add_argument('--raiz', type=Path, default=Path(__file__).resolve().parent, help='Raiz do repositório PBI_AMS.')
    args = parser.parse_args()
    root = args.raiz.resolve()
    operations = [(SEM/'Proposals.tmdl', proposals), (SEM/'_Medidas.tmdl', measures), (VIS, visual)]
    changes = []
    try:
        for rel, transform in operations:
            p = root/rel
            src, nl, bom, raw = read_text(p)
            dst = transform(src)
            if src == dst:
                print(f'Já atualizado: {rel}')
                continue
            changes.append((rel, raw, encode(dst, nl, bom)))
            print(f'Alteração planejada: {rel}')
        if not changes:
            print('Nenhuma alteração necessária.')
            return 0
        if not args.aplicar:
            print(f'Simulação concluída: {len(changes)} arquivo(s). Nenhum arquivo foi modificado.')
            return 0
        timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S_%f')
        backup = root.parent / f'{root.name}_backup_ordem_state_{timestamp}'
        backup.mkdir(parents=False, exist_ok=False)
        for rel, original, _ in changes:
            b = backup/rel
            b.parent.mkdir(parents=True, exist_ok=True)
            b.write_bytes(original)
        # Confere se os arquivos não mudaram durante a preparação.
        for rel, original, _ in changes:
            if (root/rel).read_bytes() != original:
                raise ValueError(f'Arquivo alterado durante a execução: {rel}. Feche o Desktop e tente novamente.')
        written = []
        try:
            for rel, original, modified in changes:
                p = root/rel
                written.append((p, original))
                p.write_bytes(modified)
        except Exception:
            for p, original in written:
                p.write_bytes(original)
            raise
        print(f'Aplicado com sucesso. Backup: {backup}')
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'ERRO: {exc}', file=sys.stderr)
        return 1

if __name__ == '__main__':
    raise SystemExit(main())
