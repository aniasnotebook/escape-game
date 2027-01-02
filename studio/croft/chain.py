"""Plays Les lampes Croft as the board describes it: every order of play, from the first card to the last.
Checks: no dead end, an action is never wrong first and right later, every try has an answer, every clue is met before it is needed."""
import texts as T
STEP={s['id']:s for s in T.S};RED={r[0] for r in T.R}
# what each place gives when searched, or by its button
GIVE={'A2':['A4','A5','A6','A7','A8','A9'],'A4!':['A3'],'A11':['A8','A12','B1','C1','C2'],'B2':['B3','B4'],'B6':['B7','B8'],'D1':['D2','D3','D4','D5']}
# puzzles: what has to be in hand to solve them (facts the players need), 'x!' = solved
NEED={'A4':['A4'],'A10':['A10'],'B1':['B1','A9'],'B5':['B5'],'B7':['B7'],'B8':['B8','B6'],'C2':['C2','A7','C1'],'C3':['C3','C2!'],'C5':['C5','B7!'],'D3':['D3','D2'],'E1':['E1','A10!'],'E3':['E3','A10!','D2'],'F3':['F3','D2','D3!','E2','B6','D1','A4!']}
OPEN={'A10!':'A11','B5!':'B6','C3!':'C4','D3!':'E1','E1!':'E2','E3!':'E4','F3!':'F4'}              # the button after a puzzle
CALL={'31':('B1!','B2',['A4!']),'63':('D4','F1',['A9','A3','D2','E4'])}  # number: place of the question, card, clues that give it
TOOLS={'tournevis':('A6','E1'),'rouge':('A7','C2!'),'bleue':('C1','C2!'),'manivelle':('B4',None),'valve1':('E2',None),'valve2':('E4','F2')}
# target: [there from, gone at]
ON={'A5':('A5','A10'),'A8':('A8','E1'),'A9':('A9',None),'B1':('B1','B1!'),'B7':('B7','B7!'),'C2':('C2','C2!'),'B3':('B3','B5'),'D5':('D5','E3'),'F1':('F1','F2')}
USE={('tournevis','A5'):'A10',('manivelle','B3'):'B5',('valve1','D5'):'E3',('valve2','F1'):'F2',('rouge','C2'):'+',('bleue','C2'):'+',('tournevis','A8'):'free'}
BAD={('tournevis','B1'):'R1',('tournevis','B7'):'R1',('tournevis','C2'):'R1',('tournevis','A9'):'R1',('tournevis','B3'):'R2',('tournevis','D5'):'R3',('rouge','A5'):'R5',('rouge','A8'):'R6',('rouge','B3'):'R7',('bleue','B3'):'R7',
 **{(v,p):'R8' for v in('rouge','bleue') for p in('B1','B7','A9')},('bleue','A8'):'R9',('manivelle','A8'):'R10',**{('manivelle',p):'R11' for p in('B7','C2','A9')},('valve1','A9'):'R22',('valve2','A9'):'R22',('manivelle','D5'):'R12',('manivelle','F1'):'R13',('valve1','F1'):'R14'}
MID=[('C4','C5')]
def moves(s):
    out=[]
    for p,g in GIVE.items():
        if p in s:out+=[x for x in g if x not in s]
    for p,n in NEED.items():
        if p+'!' not in s and all(x in s for x in n):out.append(p+'!')
    for a,b in list(OPEN.items())+MID+[('F2','F3'),('A1','A2')]:
        if a in s and b not in s:out.append(b)
    if 'C2!' in s and 'A4!' in s and 'C3' not in s:out.append('C3')
    if 'C5!' in s and 'B8!' in s and 'D1' not in s:out.append('D1')   # the key
    for n,(q,c,cl) in CALL.items():
        if q in s and c not in s and all(x in s for x in cl):out.append(c)
    for (t,p),r in USE.items():
        if r in STEP and r not in s and tool(s,t) and there(s,p):out.append(r)
    return set(out)
tool=lambda s,t:TOOLS[t][0] in s and TOOLS[t][1] not in s
there=lambda s,p:ON[p][0] in s and ON[p][1] not in s
if __name__=='__main__':
    start=frozenset(['A1']);seen={start:None};todo=[start];ends=0;tried=set();missing=set()
    while todo:
        s=todo.pop()
        for t in TOOLS:
            for p in ON:
                if tool(s,t) and there(s,p):
                    k=(t,p);tried.add(k)
                    if k not in USE and k not in BAD:missing.add(k)
        m=moves(s)
        if not m:
            assert 'F4' in s,('dead end',sorted(set(STEP)-s));ends+=1
        for x in m:
            n=s|{x}
            if n not in seen:seen[n]=s;todo.append(n)
    assert not missing,('a try without an answer',missing)
    assert not set(USE)&set(BAD),'wrong once, right later'
    assert {BAD[k] for k in tried if k in BAD}|{'R15','R16','R17','R18','R19','R21','R22'}==RED,RED
    unused=set(BAD)-tried;assert not unused,('can never happen',unused)
    full=[s for s in seen if not moves(s)];assert all(set(STEP)<=s for s in full)
    print(len(seen),'situations, no dead end. Every card is reached. Tries:',len(tried),', all answered.')
