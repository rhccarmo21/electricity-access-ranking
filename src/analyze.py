"""Reproduce descriptive statistics from rounded published estimates; no network required."""
import csv
import json
from pathlib import Path
from decimal import Decimal as D

ROOT = Path(__file__).resolve().parents[1]

def read(name):
    with (ROOT / 'data' / name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))

def pct(v):
    x = D(v)
    if not x.is_finite() or not 0 <= x <= 100:
        raise ValueError('percentage out of bounds')
    return x

def deficit_rate(access):
    return D(100) - pct(access)

def rank(rows, column, descending=False):
    return sorted(rows, key=lambda r: ((-1 if descending else 1)*D(r[column]), r['iso3']))

def validate(low, high, brazil):
    for rows in (low, high):
        if len(rows) != 20 or len({r['iso3'] for r in rows}) != 20:
            raise ValueError('expected 20 distinct economies per published selection')
        if any(not D(r['deficit_million']).is_finite() or D(r['deficit_million']) < 0 for r in rows):
            raise ValueError('invalid absolute deficit')
    l = {r['iso3']: D(r['deficit_million']) for r in low}
    h = {r['iso3']: D(r['deficit_million']) for r in high}
    if any(l[k] != h[k] for k in l.keys() & h.keys()):
        raise ValueError('inconsistent overlapping deficits')
    for r in low + brazil:
        pct(r['access_pct'])
    if len({(r['territory'],r['area'],r['indicator']) for r in brazil}) != len(brazil):
        raise ValueError('duplicate Brazilian observations')

def analyze():
    low, high, br = read('low_access_2024.csv'), read('high_deficit_2024.csv'), read('brazil_2025.csv')
    validate(low, high, br)
    low, high = rank(low,'access_pct'), rank(high,'deficit_million',True)
    g = {(r['year'],r['indicator']):D(r['value']) for r in read('global_context.csv')}
    total = g['2024','global_deficit']
    top3 = sum(D(r['deficit_million']) for r in high[:3])
    top20 = sum(D(r['deficit_million']) for r in high)
    b = {(r['territory'],r['area'],r['indicator']):pct(r['access_pct']) for r in br}
    get=lambda territory,area,indicator='any_source':b[territory,area,indicator]
    rural, urban = get('Brazil','rural'),get('Brazil','urban')
    region_rates = [pct(r['access_pct']) for r in br if r['territory']!='Brazil' and r['area']=='all' and r['indicator']=='any_source']
    return {'world_access_gain_pp_2015_2024':g['2024','global_access']-g['2015','global_access'],
            'top3_deficit_million':top3,'top3_global_share_pct_approx':(100*top3/total).quantize(D('0.1')),
            'top20_deficit_million':top20,'top20_global_share_pct_approx':(100*top20/total).quantize(D('0.1')),
            'sub_saharan_rural_deficit_increase_million':g['2024','sub_saharan_rural_deficit']-g['2010','sub_saharan_rural_deficit'],
            'low_access_economies_below_50_pct':sum(pct(r['access_pct'])<50 for r in low),
            'brazil_urban_rural_gap_pp':urban-rural,'brazil_regional_gap_pp':max(region_rates)-min(region_rates),
            'brazil_rural_deficit_pct_approx':deficit_rate(rural),'brazil_urban_deficit_pct_approx':deficit_rate(urban),
            'north_rural_no_grid_pct_approx':deficit_rate(get('North','rural','grid_only'))}

def main():
    result=analyze()
    out=ROOT/'reports'/'metrics.json'
    out.write_text(json.dumps(result,default=float,indent=2)+'\n',encoding='utf-8')
    print(out.read_text())

if __name__=='__main__': main()
