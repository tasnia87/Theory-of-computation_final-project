import re
TRANS={'q0':{'C':'q1','S':'q2'},'q1':{'S':'q2'},'q2':{'M':'q3'},'q3':{'A':'q4'},'q4':{'O':'q5'},'q5':{'T':'q6'},'q6':{},'qd':{}}
VERBS='generate display export send store delete update retrieve validate create'.split()
SUBJECTS=['the system','the application','the server','the platform']
def classify(text):
    text=text.strip().lower().rstrip('.').strip(); tokens=[]
    if text.startswith(('when ','if ','while ')):
        if ',' not in text: return ['?']
        condition,text=text.split(',',1); tokens.append('C'); text=text.strip()
    for s in SUBJECTS:
        if text==s or text.startswith(s+' '):
            tokens.append('S'); text=text[len(s):].strip(); break
    words=text.split()
    if words and words[0]=='shall': tokens.append('M'); words.pop(0)
    if words and words[0] in VERBS: tokens.append('A'); words.pop(0)
    tail=' '.join(words)
    parts=re.split(r'\b(within|at most|no later than)\b',tail,maxsplit=1)
    obj=parts[0].strip()
    if obj: tokens.append('O' if re.fullmatch(r'[a-z0-9]+(?:[ -][a-z0-9]+)*',obj) and not any(w in obj.split() for w in ['shall','should','must']) else '?')
    if len(parts)>1: tokens.append('T' if parts[2].strip() else '?')
    return tokens

def recognize(tokens):
    state='q0'; trace=[state]; error=None
    for i,t in enumerate(tokens):
        nxt=TRANS[state].get(t,'qd')
        if nxt=='qd' and error is None: error=f'Unexpected {t} at position {i+1}; expected {list(TRANS[state])}'
        state=nxt; trace.append(state)
    accepted=state in ('q5','q6')
    return accepted,trace,error or ('' if accepted else f'Incomplete pattern; expected {list(TRANS[state])}')

def validate(text):
    tokens=classify(text); accepted,trace,error=recognize(tokens)
    return dict(tokens=tokens,accepted=accepted,trace=trace,error=error)
