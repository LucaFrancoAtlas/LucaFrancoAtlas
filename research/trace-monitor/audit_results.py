"""Audit arithmetic and source identity of bundled historical reports (not authenticity)."""
from pathlib import Path
import hashlib, json, statistics
ROOT=Path(__file__).resolve().parent
E=ROOT/'evidence'
def require(v,msg):
    if not v: raise AssertionError(msg)
ks=(1,2,4,8,16,31,64)
w=json.loads((E/'composition_windows.txt').read_text(encoding='utf-8-sig').split('{',1)[1].join(['{','']))
a=json.loads((E/'ultimate_linux_quick.json').read_text())
l=json.loads((E/'composition_linux.json').read_text())
require(w['status']==l['status']==a['status']=='PASS_LOCAL_MATH','reported status')
require(w['mode']=='full' and a['mode']=='quick' and a['performance_gate']=='NOT_ELIGIBLE','mode')
for rep in (w,l):
    require(tuple(x['K'] for x in rep['math'])==ks,'thresholds')
    for r in rep['math']:
        k=r['K'];s=12*k+5;t=2*(k+1)*(k+2)
        require((r['states'],r['final_classes'],r['rules'],r['pair_products'],r['distinguishable_pairs'],r['all_rule_answers'])==(s,8*k+3,t,s*s,s*(s-1)//2,s*t),'counts')
require(tuple(r['K'] for r in a['algebra'])==ks,'new thresholds')
for r in a['algebra']:
    s=12*r['K']+5
    require((r['states'],r['products'],r['generator_associativity_checks'],r['triples_covered_by_induction'],r['distinguishable_pairs'])==(s,s*s,5*s*s,s**3,s*(s-1)//2),'new algebra counts')
for name,digest in a['source_sha256'].items():
    require(hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,'source '+name)
r=[x for x in w['benchmark'] if x['n']==1000000 and x['shape']=='dense']
require(len(r)==3,'benchmark repetitions')
med={key:statistics.median(x[key] for x in r) for key in ('native_rescan_ms','positions_total_ms','index_total_ms')}
print(json.dumps(dict(status='PASS_REPORT_ARITHMETIC_AND_SOURCE_BINDING',windows_counts={key:sum(x[key] for x in w['math']) for key in ('pair_products','distinguishable_pairs','all_rule_answers')},linux_generator_checks=sum(x['generator_associativity_checks'] for x in a['algebra']),induction_triples=sum(x['triples_covered_by_induction'] for x in a['algebra']),windows_medians_ms=med,windows_position_factor=med['positions_total_ms']/med['index_total_ms'],source_hashes=len(a['source_sha256']),new_full_performance='PENDING'),indent=2))
