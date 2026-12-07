"""Execute a pinned first-round voting function on a frozen finite cohort."""
from pathlib import Path
from itertools import permutations,product
from collections import Counter
from fractions import Fraction
from types import SimpleNamespace
import ast,hashlib,json,time
import baseline_vote as baseline
ROOT=Path(__file__).resolve().parent

class FixedPredictor:
    def __init__(self,tactic,score):
        self.tactic=tactic;self.score=score;self.training_args=SimpleNamespace(no_goal_head=False)
    def predictKTactics(self,args,context,count,blacklist):
        assert count==1
        return [baseline.Prediction(self.tactic,self.score,self.score)]

class FixedContext:
    def as_tcontext(self):return None

class FixedShuffle:
    @staticmethod
    def shuffle(values):pass

def gated(heads,scores):
    counts=Counter(heads);maximum=max(counts.values());winner=None;certainty=Fraction(0)
    for head,score in zip(heads,scores):
        if counts[head]==maximum and score>=certainty:winner=head;certainty=score
    return winner

def census():
    spec=json.loads((ROOT/'inputs.json').read_text());code=(ROOT/'baseline_vote.py').read_text();node=next(n for n in ast.parse(code).body if isinstance(n,ast.FunctionDef)and n.name=='votefunc');text='\n'.join(code.splitlines()[node.lineno-1:node.end_lineno])+'\n';assert hashlib.sha256(text.encode()).hexdigest()==spec['source_function_sha256']
    baseline.random=FixedShuffle;orders=list(permutations(range(4)));rows=[];by_count={str(m):dict(fixtures=0,lower_count_winner=0,reference_difference=0,gated_difference=0)for m in spec['model_counts']}
    for m in spec['model_counts']:
        for counts in product(range(m+1),repeat=4):
            if sum(counts)!=m:continue
            for oi,order in enumerate(orders):
                heads=[i for i in order for _ in range(counts[i])]
                for si,profile in enumerate(spec['score_profiles']):
                    scores=[Fraction(profile['scores'][h],spec['score_denominator'])for h in heads];predictors=[FixedPredictor(spec['tactics'][h],s)for h,s in zip(heads,scores)];args=SimpleNamespace(max_term_length=45,blacklisted_tactics=[],max_attempts=1,no_goal_head=False)
                    result=baseline.votefunc(args,FixedContext(),None,predictors);source=spec['tactics'].index(result[0].prediction)
                    maximum=max(counts);eligible=[h for h in set(heads)if counts[h]==maximum]
                    # Reference ranks eligible candidate heads by confidence, then last position.
                    reference=max((s,j,h)for j,(h,s)in enumerate(zip(heads,scores))if h in eligible)[2]
                    corrected=gated(heads,scores);row=[m,*counts,oi,si,source,reference,corrected,counts[source],maximum];rows.append(row)
                    b=by_count[str(m)];b['fixtures']+=1;b['lower_count_winner']+=int(counts[source]<maximum);b['reference_difference']+=int(source!=reference);b['gated_difference']+=int(corrected!=reference)
    assert len(rows)==35280
    total={k:sum(v[k]for v in by_count.values())for k in ['fixtures','lower_count_winner','reference_difference','gated_difference']}
    return dict(schema=1,spec=spec,input_sha256=hashlib.sha256((ROOT/'inputs.json').read_bytes()).hexdigest(),columns=['models','intros_votes','unfold_votes','simpl_votes','auto_votes','block_order_index','score_profile_index','released_winner','reference_winner','gated_winner','released_winner_votes','maximum_votes'],summary=total,by_model_count=by_count,rows=rows)

if __name__=='__main__':
    start=time.time();(ROOT/'results').mkdir(exist_ok=True);d=census();f=ROOT/'results/study.json';f.write_text(json.dumps(d,separators=(',',':'))+'\n');(ROOT/'analysis/run.json').write_text(json.dumps(dict(command='python3 run.py',seconds=time.time()-start,sha256=hashlib.sha256(f.read_bytes()).hexdigest()),indent=2)+'\n');print(json.dumps(dict(summary=d['summary'],by_model_count=d['by_model_count']),indent=2))
