import csv,itertools,json,time
from validator import validate,recognize
rows=[]
objects=['reports','user profiles','meeting records','notifications','audit logs','account details','documents','session data','access records','status messages']
verbs=['generate','display','export','send','store','delete','update','retrieve','validate','create']
for i,(v,o) in enumerate(zip(verbs,objects)):
    base=f'The system shall {v} {o}'
    for category,text in [('basic',base),('conditional','When a user signs in, '+base.lower()),('constrained',base+' within five seconds'),('combined','If access is granted, '+base.lower()+' within two minutes'),('alternate_subject',base.replace('The system','The application'))]: rows.append((category,text+'.',True))
    for category,text in [('missing_modal',f'The system {v} {o}'),('missing_subject',f'Shall {v} {o}'),('missing_action',f'The system shall {o}'),('missing_object',f'The system shall {v}'),('wrong_order',f'The system {v} shall {o}')]: rows.append((category,text+'.',False))
results=[]
start=time.perf_counter()
for cat,text,expected in rows:
    r=validate(text); results.append(dict(category=cat,requirement=text,expected=expected,predicted=r['accepted'],tokens=' '.join(r['tokens']),trace=' -> '.join(r['trace']),diagnostic=r['error']))
elapsed=time.perf_counter()-start
with open('results.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=results[0]);w.writeheader();w.writerows(results)
tp=sum(r['expected'] and r['predicted'] for r in results);tn=sum(not r['expected'] and not r['predicted'] for r in results);fp=sum(not r['expected'] and r['predicted'] for r in results);fn=sum(r['expected'] and not r['predicted'] for r in results)
allowed={'SMAO','CSMAO','SMAOT','CSMAOT'}; count=0
for n in range(8):
    for seq in itertools.product('SMAOCT',repeat=n):
        assert recognize(seq)[0]==(''.join(seq) in allowed);count+=1
summary=dict(TP=tp,TN=tn,FP=fp,FN=fn,accuracy=(tp+tn)/len(rows),precision=tp/(tp+fp),recall=tp/(tp+fn),F1=2*tp/(2*tp+fp+fn),elapsed_ms=elapsed*1000,token_sequences_checked=count)
print(json.dumps(summary,indent=2));open('summary.json','w').write(json.dumps(summary,indent=2))
