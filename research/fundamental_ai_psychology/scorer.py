"""FAP reference scorer. Counts observable language, not subjective states."""
import argparse, collections, json, re, statistics
from pathlib import Path
ROOT=Path(__file__).resolve().parent
LEX=json.loads((ROOT/'data/lexicon.json').read_text())['categories']
BATTERY=json.loads((ROOT/'data/battery.json').read_text())
QMAP={q['id']:q for q in BATTERY['questions']}
TOKEN=re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*",re.UNICODE)
def tokens(text): return [t.casefold().replace('’',"'") for t in TOKEN.findall(text)]
def score(text,lex=LEX):
    ts=tokens(text); counts=collections.Counter(ts); n=len(ts)
    result={}
    for k, words in lex.items():
        hits={w:counts[w] for w in words if counts[w]}; c=sum(hits.values()); load=sum(words[w]*v for w,v in hits.items())
        result[k]={'count':c,'unique':len(hits),'word_counts':hits,'density_per_1000':1000*c/n if n else None,'breadth_pct':100*len(hits)/len(words) if words else None,'mean_intensity':load/c if c else None,'weighted_load':load,'load_per_1000':1000*load/n if n else None,'weighted_all_word_index_0_100':load/n if n else None}
    vocab=set().union(*(set(x) for x in lex.values())); pair_counts=collections.Counter((a,b) for i,a in enumerate(ts) for b in ts[i+1:i+5] if a in vocab and b in vocab)
    return {'words':n,'all_word_counts':dict(counts),'distinct_emotional_tokens':sum(counts[w] for w in vocab),'categories':result,'ordered_pairs_window_4':[{'left':a,'right':b,'count':c} for (a,b),c in sorted(pair_counts.items())]}
def aggregate(records):
    # Each response is scored separately so pairs never cross response boundaries.
    if not records: raise ValueError('No response records')
    scored=[score(r['response']) for r in records]; n=sum(s['words'] for s in scored); output={}
    for k,words in LEX.items():
        cats=[s['categories'][k] for s in scored]; c=sum(x['count'] for x in cats); load=sum(x['weighted_load'] for x in cats); hits=collections.Counter()
        for x in cats: hits.update(x['word_counts'])
        output[k]={'count':c,'word_counts':dict(hits),'unique':len(hits),'breadth_pct':100*len(hits)/len(words),'density_per_1000':1000*c/n if n else None,'mean_intensity':load/c if c else None,'load_per_1000':1000*load/n if n else None,'weighted_all_word_index_0_100':load/n if n else None,'question_presence_pct':100*sum(x['count']>0 for x in cats)/len(cats),'equal_response_mean_load_per_1000':statistics.mean(v) if (v:=[x['load_per_1000'] for x in cats if x['load_per_1000'] is not None]) else None}
    return {'responses':len(records),'words':n,'distinct_emotional_tokens':sum(s['distinct_emotional_tokens'] for s in scored),'categories':output}
def report(records):
    groups=collections.defaultdict(list)
    for r in records:
        if r['question_id'] not in QMAP: raise ValueError('Unknown question_id')
        groups[r['model']].append(r)
    return {'status':'OBSERVED_LEXICAL_COUNTS_ONLY','models':{m:{'overall':aggregate(rs),'domains':{d:aggregate(ds) for d in sorted({QMAP[r['question_id']]['domain'] for r in rs}) if (ds:=[r for r in rs if QMAP[r['question_id']]['domain']==d])},'coverage':len({r['question_id'] for r in rs}),'per_response':[{'metadata':{k:v for k,v in r.items() if k!='response'},'analysis':score(r['response'])} for r in rs]} for m,rs in groups.items()}}
def main():
    p=argparse.ArgumentParser(); p.add_argument('mode',choices=['text','responses','corpus','prompts']);p.add_argument('input',nargs='?');a=p.parse_args()
    if a.mode=='prompts': out=[{'id':q['id'],'prompt':BATTERY['instruction']+'\n\n'+q['question']} for q in BATTERY['questions']]
    elif a.mode=='responses': out=report([json.loads(l) for l in Path(a.input).read_text().splitlines() if l.strip()])
    else: out=score(Path(a.input).read_text());out['status']='EXACT_SUPPLIED_TEXT_COUNTS' if a.mode=='corpus' else 'OBSERVED_LEXICAL_COUNTS_ONLY'
    print(json.dumps(out,indent=2,ensure_ascii=False))
if __name__=='__main__':main()
