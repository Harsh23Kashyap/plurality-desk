"""Independent integer reconstruction of the complete first-round vote audit."""
from pathlib import Path
from itertools import permutations
from collections import defaultdict
from copy import deepcopy
import hashlib,json
ROOT=Path(__file__).resolve().parent

def validate(d):
    spec=json.loads((ROOT/'inputs.json').read_text());assert d['spec']==spec and len(d['rows'])==35280
    assert d['input_sha256']==hashlib.sha256((ROOT/'inputs.json').read_bytes()).hexdigest()
    orders=list(permutations(range(4)));index=0;by={str(m):dict(fixtures=0,lower_count_winner=0,reference_difference=0,gated_difference=0)for m in range(2,9)}
    for m in range(2,9):
        for a in range(m+1):
            for b in range(m-a+1):
                for c in range(m-a-b+1):
                    counts=[a,b,c,m-a-b-c]
                    for oi,order in enumerate(orders):
                        first={};last={};offset=0
                        for h in order:
                            if counts[h]:first[h]=offset;last[h]=offset+counts[h]-1
                            offset+=counts[h]
                        ranked=sorted(first,key=lambda h:(-counts[h],first[h]));maximum=max(counts)
                        if len(ranked)==1 or counts[ranked[0]]>counts[ranked[1]]:eligible=[ranked[0]]
                        else:eligible=[ranked[0]]+[right for left,right in zip(ranked,ranked[1:])if counts[left]==counts[right]]
                        for si,profile in enumerate(spec['score_profiles']):
                            row=d['rows'][index];assert row[:7]==[m,*counts,oi,si]and len(row)==12
                            scores=profile['scores'];source=max(eligible,key=lambda h:(scores[h],eligible.index(h)));proper=max((h for h in first if counts[h]==maximum),key=lambda h:(scores[h],last[h]))
                            assert row[7:]==[source,proper,proper,counts[source],maximum]
                            assert counts[row[9]]==maximum
                            cell=by[str(m)];cell['fixtures']+=1;cell['lower_count_winner']+=int(counts[source]<maximum);cell['reference_difference']+=int(source!=proper);index+=1
    assert index==35280 and d['by_model_count']==by
    totals={key:sum(v[key]for v in by.values())for key in ['fixtures','lower_count_winner','reference_difference','gated_difference']};assert d['summary']==totals
    return dict(summary=totals,by_model_count=by,rows_independently_checked=index)

if __name__=='__main__':
    original=json.loads((ROOT/'results/study.json').read_text());out=validate(original);rejected=[]
    for name in ['altered_winner','altered_vote_count','altered_input','missing_row']:
        bad=deepcopy(original)
        if name=='altered_winner':bad['rows'][0][7]=(bad['rows'][0][7]+1)%4
        elif name=='altered_vote_count':bad['rows'][0][10]+=1
        elif name=='altered_input':bad['rows'][0][1]+=1
        else:bad['rows'].pop()
        try:validate(bad)
        except(AssertionError,KeyError):rejected.append(name)
        else:raise AssertionError('Accepted corruption '+name)
    out.update(corruptions_rejected=rejected,study_sha256=hashlib.sha256((ROOT/'results/study.json').read_bytes()).hexdigest(),scope='Independent same-author analytic checker, not external review');(ROOT/'results/independent-check.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
