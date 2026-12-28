"""Data reliability and AI workflow triage. Synthetic-data learning project, stdlib only."""
import json, random, statistics
def generate_feed(n=400, seed=11):
    rng=random.Random(seed); rows=[]
    for i in range(n):
        rows.append({"id":i if rng.random()>0.02 else max(0,i-1),"partner":["A","B","C"][i%3],"price":None if rng.random()<0.03 else round(rng.uniform(40,500),2),"age_hours":round(rng.expovariate(0.5),2),"schema_ok":rng.random()>0.01})
    return rows
def quality_checks(rows, freshness_limit=6):
    ids=[r["id"] for r in rows]; prices=[r["price"] for r in rows if r["price"] is not None]
    mu,sd=statistics.mean(prices),statistics.pstdev(prices) or 1
    checks={"duplicate_rate":round(1-len(set(ids))/len(ids),4),"missing_price_rate":round(1-len(prices)/len(rows),4),"stale_rate":round(sum(r["age_hours"]>freshness_limit for r in rows)/len(rows),4),"schema_error_rate":round(sum(not r["schema_ok"] for r in rows)/len(rows),4),"price_outlier_rate":round(sum(abs(p-mu)/sd>3 for p in prices)/len(rows),4)}
    checks["health_score"]=round(max(0,100-400*sum(checks.values())),1)
    checks["severity"]="critical" if checks["health_score"]<70 else "warning" if checks["health_score"]<90 else "healthy"
    return checks
def partner_metrics(rows):
    out={}
    for p in sorted({r["partner"] for r in rows}):
        sub=[r for r in rows if r["partner"]==p]
        out[p]={"records":len(sub),"freshness_hours":round(statistics.mean(r["age_hours"] for r in sub),2),"completeness":round(sum(r["price"] is not None for r in sub)/len(sub),4)}
    return out
def triage_note(note):
    text=note.lower()
    if any(w in text for w in ["stale","delay","late","fresh"]): return {"category":"freshness","route":"data engineering","human_approval_required":True}
    if any(w in text for w in ["price","currency","outlier"]): return {"category":"pricing","route":"partner operations","human_approval_required":True}
    if any(w in text for w in ["missing","schema","column"]): return {"category":"schema","route":"data engineering","human_approval_required":True}
    return {"category":"general","route":"analytics","human_approval_required":True}
def run_pipeline():
    rows=generate_feed()
    return {"project":"Data Reliability Monitoring and AI Assisted Analytics Workflows","quality":quality_checks(rows),"partners":partner_metrics(rows),"triage_example":triage_note("Partner feed is stale and prices look delayed")}
if __name__=="__main__": print(json.dumps(run_pipeline(),indent=2))
