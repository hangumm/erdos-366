"""Audit the fresh revision replay records. This is not a re-execution."""
from pathlib import Path
import csv, hashlib, json, zipfile
ROOT=Path(__file__).resolve().parent
with (ROOT/'ranges.csv').open() as f:
    rows=[tuple(map(int,r)) for r in list(csv.reader(f))[1:]]
by_d={}
for d,r,m2,m3,lo,hi in rows:
    if d in by_d:
        assert by_d[d][:2]==(r,lo)
        hi=max(hi,by_d[d][2])
    by_d[d]=(r,lo,hi)
with (ROOT/'per_D_comparison.csv').open() as f:
    expected={int(r['D']):[int(r[k]) for k in ('raw','admissible','survivors','hits')] for r in csv.DictReader(f)}
with zipfile.ZipFile(ROOT/'revision_replay_certificate.zip') as z:
    m=json.loads(z.read('metadata.json'))
    assert m['engine_sha256']==hashlib.sha256((ROOT/'search_alternative.cpp').read_bytes()).hexdigest()
    assert m['ranges_sha256']==hashlib.sha256((ROOT/'ranges.csv').read_bytes()).hexdigest()
    seen=set()
    total=[0]*4
    for d,(r,lo,hi) in by_d.items():
        sub=[0]*4
        for a in range(lo,hi+1,m['chunk']):
            b=min(a+m['chunk'],hi+1)
            name=f'records/D{d}_{a}_{b}.done'
            data=z.read(name)
            assert hashlib.sha256(data).hexdigest()==m['sha256'][name]
            lines=data.decode('ascii').splitlines()
            ver,dd,rr,aa,bb,*counts=lines[0].split()
            counts=list(map(int,counts))
            assert ver=='AF366-v1' and tuple(map(int,(dd,rr,aa,bb)))==(d,r,a,b)
            assert counts[0]==b-a and counts==sorted(counts,reverse=True) and counts[-1]>=0
            assert len(lines)==2+counts[-1] and lines[-1]=='END'
            sub=[x+y for x,y in zip(sub,counts)]
            seen.add(name)
        assert sub==expected[d]
        total=[x+y for x,y in zip(total,sub)]
    assert seen==set(m['sha256'])==set(z.namelist())-{'metadata.json'}
    assert len(seen)==m['segments'] and total==m['counts']
    print('Revision replay certificate PASS:',len(seen),'segments, totals',total)
