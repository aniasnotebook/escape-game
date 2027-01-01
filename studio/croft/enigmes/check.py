"""SPOILERS. Proofs that the new puzzles of Les lampes have one answer and need every clue."""
import itertools as I,random
# 1. traces on the five screws of lamp 38. Soot fades from 4 to 1 to 5; the wax on 2 is whole and on 4 it is broken; only 3 has the double scratch of the chipped blade
T=[('soot',lambda p:p[4]<p[1]<p[5]),('wax',lambda p:p[2]<p[4]),('chip',lambda p:all(p[3]>p[k] for k in(1,2,4,5)))]
def orders(cl):return [o for o in I.permutations((1,2,3,4,5)) if all(f({s:i for i,s in enumerate(o)}) for _,f in cl)]
print('traces',orders(T),{n:len(orders([c for c in T if c[0]!=n])) for n,_ in T})
# 2. cipher: ADA is known, then the street, among the lanes of the plan
pat=lambda w:tuple(w.index(c) for c in w)
ST=['MARL LANE','HALL LANE','EARL LANE','MALT LANE','MILL LANE','PARK LANE','COAL LANE']
print('street',[s for s in ST if pat(s)==pat('MARL LANE') and [i for i,c in enumerate(s) if c=='A']==[1,6]])
M='ADA MARL LANE TRENTE ET UN TOURNE LA LANTERNE';print('letters',len(set(M)-{' '}),sorted(set(M)-{' '}))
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
if __name__=='__main__':print('street of houses',street())
