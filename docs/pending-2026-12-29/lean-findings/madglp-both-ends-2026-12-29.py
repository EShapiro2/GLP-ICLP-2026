"""Two goals t(Y, Y?, Z) and e of agent q, to which agent p sends Y and Y? over two links: the example of the head of File 1.
It counts the answers of 400 random runs: yes, no, or none when the two came in the other order.  By GLP T24, 2026-12-29."""
import sys; sys.path.insert(0,__import__('os').path.dirname(__file__))
import random,importlib; M=importlib.import_module('madglp-check-2026-12-29')
def add(l):
    h,_,b=l.rstrip('.').partition(':-'); M.PROG.append((M.parse(h)[0],M.parse(b)))
add("t(w(a), r(W), U?) :- e(W?, U)."); add("e(a, yes)."); add("e(_, no).")
M.PROG.insert(1,(M.parse("d([tt|U],N,[Z?|V?],O?,[A,B|St])")[0],M.parse("t(B?,A?,Z), d(U?,N?,V,O,St?)")))
S=M.S;lst=M.lst
def go(seed,q='q'):
    rng=random.Random(seed);m=M.Mad('pq',rng)
    cmds={'p':[S('newpair'),S('send',S(q)),S('send',S(q))],'q':[S('tt')]}
    while True:
        E=m.enabled()
        for p in 'pq':
            if cmds[p] and m.a[p].started and any(t[1]=='person' for i,t in m.a[p].F): E.append(('in',p))
        # q asks only when it has both ends
        def has(q): return any(t[1]=='d' and t[6][0]=='S' and len(str(t[6]))>70 for i,t in m.a[q].A+[x for x,_ in m.a[q].S])
        E=[e for e in E if e!=('in','q') or has('q')]
        if not E: break
        e=rng.choice(E)
        if e[0]=='in':
            p=e[1];u=next(t for i,t in m.a[p].F if t[1]=='person')[3]
            while u[0]=='S': u=u[3]
            e=('input',p,u[1],M.cons(cmds[p].pop(0),M.R(m.new(p))))
        m.step(e)
    pr=next(t for i,t in m.a['q'].F if t[1]=='person')[2]
    return pr[2][1] if pr[0]=='S' and pr[2][0]=='S' else str(pr)[:200]
from collections import Counter
print(Counter(go(s) for s in range(400)))
