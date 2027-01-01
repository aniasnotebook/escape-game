"""SPOILERS. Proofs that the new puzzles of Les lampes have one answer and need every clue."""
import itertools as I,random
# 1. traces on the five screws of lamp 38. Soot fades from 4 to 1 to 5; the wax ran only once, over 2 and 4: whole on 2 (turned before), broken on 4 (turned after); only 3 has the double scratch of the chipped blade
T=[('soot',lambda p:p[4]<p[1]<p[5]),('wax',lambda p:p[2]<p[4]),('chip',lambda p:all(p[3]>p[k] for k in(1,2,4,5)))]
def orders(cl):return [o for o in I.permutations((1,2,3,4,5)) if all(f({s:i for i,s in enumerate(o)}) for _,f in cl)]
print('traces',orders(T),{n:len(orders([c for c in T if c[0]!=n])) for n,_ in T})
# 2. cipher: ADA is known, then the street, among the lanes of the plan
pat=lambda w:tuple(w.index(c) for c in w)
ST=['HALL STREET','MALT LANE','EARL LANE','COAL YARD','PARK LANE','MARL LANE','MILL ROW']
print('street',[s for s in ST if pat(s)==pat('MARL LANE') and [i for i,c in enumerate(s) if c=='A']==[1,6]])
M='ADA MARL LANE TRENTE ET UN TOURNE LA LANTERNE';print('letters',len(set(M)-{' '}),sorted(set(M)-{' '}))
# 2b. the lantern: one evening, four moments (oil, soot, lit, smoke). Oil never rises, soot never falls
E={'vague':(2,2),'triangle':(3,0),'carre':(1,3),'rond':(2,1)}
good=lambda o,f:all(f(E[a],E[b]) for a,b in zip(o,o[1:]))
print('lantern',[o for o in I.permutations(E) if good(o,lambda a,b:a[0]>=b[0] and a[1]<=b[1])],'oil alone:',sum(good(o,lambda a,b:a[0]>=b[0]) for o in I.permutations(E)))
# 3. the street: seven houses, a height and a number of chimneys each; the moon rises on the left, the clock stands on the right
NUM=[41,43,45,47,49,51,53]
CL={'r1':('une maison plus haute me cache l’horloge',lambda h,c,i:any(x>h[i] for x in h[i+1:])),
 'r2':('mon voisin de gauche a plus de cheminées',lambda h,c,i:i>0 and c[i-1]>c[i]),
 'b1':('mon toit prend la lune dès qu’elle se lève',lambda h,c,i:all(x<=h[i] for x in h[:i])),
 'b2':('une seule autre maison a autant de cheminées',lambda h,c,i:c.count(c[i])==2)}
def who(h,c,k):return [NUM[i] for i in range(7) if all(CL[x][1](h,c,i) for x in k)]
def street():
    best=None
    for s in range(400000):
        r=random.Random(s);h=[r.randint(2,5) for _ in NUM];c=[r.randint(1,4) for _ in NUM]
        if who(h,c,CL)!=[47]:continue
        w=[len(who(h,c,[x for x in CL if x!=k])) for k in CL];a,b=len(who(h,c,['r1','r2'])),len(who(h,c,['b1','b2']))
        if min(w)>=2 and a>=3 and b>=2 and len(set(h))>=3 and h[2]!=h[3]!=h[4]:
            q=(min(w),sum(w)+a+b)
            if not best or q>best[0]:best=(q,h,c,w,a,b)
    return best
# 4. the eight nights: nights 1 to 7, the last one is 7, at least one theft each
W=(15,23,38,49,51,67,76,94)
RULE={'15':lambda n,p:n[15]==p-1,'23':lambda n,p:n[23]==4,'38':lambda n,p:n[38]==7,'49':lambda n,p:n[49]==6,'51':lambda n,p:n[51]==p+1,'67':lambda n,p:n[67]==1 and all(n[w]>1 for w in W if w!=67),'76':lambda n,p:n[76]==n[49]-1,'94':lambda n,p:n[94]==p}
def nights(rules):
    o=set()
    for v in I.product(range(1,8),repeat=8):
        if len(set(v))!=7:continue
        n=dict(zip(W,v))
        if any(all(RULE[r](n,p) for r in rules) for p in range(2,7)):o.add(v)
    return o
# 5. the door is the lamp seen from behind: 1 top, 2 upper right, 3 lower right, 4 lower left, 5 upper left
MIR={1:1,2:5,5:2,3:4,4:3};print('door',[MIR[x] for x in (2,4,1,5,3)])
# 6. the letter: five folds, only one pair makes sense
if __name__=='__main__':
    a=nights(RULE);print('nights',[dict(zip(W,v)) for v in a])
if __name__=='__main__':print('street of houses',who([3,3,2,3,4,4,5],[4,3,2,1,2,4,1],CL))
