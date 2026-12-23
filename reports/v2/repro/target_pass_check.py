import os, sys, json
os.environ["IBDB_SISTER_VERSION"]="v2"   # corrected-sister runs
from concurrent.futures import ProcessPoolExecutor
from ibdb import config
from ibdb.generator.build import make_corpus, LANGUAGES
from ibdb.generator.calibrate import load_knobs
from ibdb.stats import corpus_stats, check_targets
SCRIPTS=["logographic","syllabic","logosyllabic","alphabetic"]
def job(a):
    lang,st,seed,gv=a
    knobs,spec=load_knobs("full",lang,st,gv)
    c,k,info=make_corpus(lang,spec,2906,4.6,seed,knobs,generator_version=gv)
    logical=[t.tolist() for t in c.logical()]
    s=corpus_stats(logical,config.targets()["targets"],seed=seed)
    cal={kk:v["ok"] for kk,v in check_targets(s,config.regime_targets("full")).items()}
    return {"lang":lang,"st":st,"seed":seed,"gv":gv,"all":all(cal.values()),"fails":[kk for kk,v in cal.items() if not v]}
if __name__=="__main__":
    jobs=[(l,s,sd,gv) for l in LANGUAGES for s in SCRIPTS for sd in range(6) for gv in ("v1","v2")]
    with ProcessPoolExecutor(4) as ex: out=list(ex.map(job,jobs))
    json.dump(out,open(sys.argv[1],"w"))
    for gv in ("v1","v2"):
        for seeds in ((0,1,2),(3,4,5)):
            for incl in (True,False):
                g=[r for r in out if r["gv"]==gv and r["seed"] in seeds and (incl or r["lang"]!="tamil")]
                print(gv,seeds,"with Tamil" if incl else "no Tamil",f"{sum(r['all'] for r in g)}/{len(g)} = {100*sum(r['all'] for r in g)/len(g):.1f}%")
