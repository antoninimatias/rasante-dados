"""Gera os dados do app Rasante a partir de fontes públicas.

  python3 gerar.py voos registros.csv saida/     voos registrados na ANAC, próximos 45 dias
  python3 gerar.py rotas standing-data/ saida/   rotas por código de voo (VRS Standing Data, CC0)
"""
import csv, datetime as D, json, pathlib, re, sys

CAMPOS = ['Cód. Empresa', 'Nº Voo', 'Seg', 'Ter', 'Qua', 'Qui', 'Sex', 'Sáb', 'Dom', 'Início Operação', 'Fim Operação', 'Cód. Origem', 'Cód Destino', 'Horário Partida', 'Horário Chegada', 'Tipo Serviço']

def voos(origem, saida, hoje=None, dias=45):
    hoje = hoje or D.datetime.now(D.timezone.utc).date()
    linhas = open(origem, encoding='utf-8-sig').read().splitlines()
    topo = next((i for i, l in enumerate(linhas[:5]) if l.startswith('Cód. Empresa;')), None)
    if topo is None: sys.exit('O arquivo não é a lista de voos da ANAC. Começa com: ' + linhas[0][:120] if linhas else 'Arquivo vazio')
    de, ate, out, lidas = str(hoje - D.timedelta(1)), str(hoje + D.timedelta(dias)), set(), 0
    for r in csv.DictReader(linhas[topo:], delimiter=';'):
        lidas += 1
        e, n, *dd, ini, fim, a, b, p, c, tipo = (r[k] or '' for k in CAMPOS)
        if fim < de or ini > ate or tipo.startswith('SOBREVOOS'): continue
        semana = ''.join(x for x in dd if x in '1234567' and x)
        if not (re.fullmatch('[A-Z0-9]{3}', e) and re.fullmatch('[A-Z0-9]{1,6}', n) and re.fullmatch(r'\d\d:\d\d', p) and re.fullmatch(r'\d\d:\d\d', c) and semana): continue
        out.add(','.join([e + (n.lstrip('0') or '0'), semana, ini.replace('-', ''), fim.replace('-', ''), a, b, p.replace(':', ''), c.replace(':', '')]))
    if lidas < 20000 or len(out) < 5000: sys.exit(f'Arquivo incompleto: {lidas} linhas lidas, {len(out)} aproveitadas')
    pathlib.Path(saida, 'voos.txt').write_text('\n'.join(sorted(out)) + '\n')
    print(lidas, 'linhas lidas,', len(out), 'aproveitadas')

def rotas(origem, saida):
    por, n = {}, 0
    for f in sorted(pathlib.Path(origem, 'routes').rglob('*.csv')):
        for r in csv.DictReader(open(f, encoding='utf-8-sig')):
            c, a = r['Callsign'], r['AirportCodes']
            if re.fullmatch(r'[A-Z]{3}\d[A-Z0-9]{0,4}', c) and re.fullmatch(r'[A-Z0-9]{3,4}(-[A-Z0-9]{3,4})+', a):
                por.setdefault(c[:3], {})[c[3:]] = a; n += 1
    if n < 300000: sys.exit(f'Base de rotas incompleta: {n}')
    pasta = pathlib.Path(saida, 'rotas'); pasta.mkdir(parents=True, exist_ok=True)
    for f in pasta.glob('*.json'): f.unlink()
    for k, v in por.items(): (pasta / (k + '.json')).write_text(json.dumps(v, separators=(',', ':')))
    print(n, 'rotas de', len(por), 'companhias')

if __name__ == '__main__': {'voos': voos, 'rotas': rotas}[sys.argv[1]](*sys.argv[2:])
