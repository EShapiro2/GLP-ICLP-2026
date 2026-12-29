"""madGLP by the definitions of File 2, with the mapping pi, checked after each transition.  By GLP T24, 2026-12-29.

python3 -I madglp-check-2026-12-29.py 0 1000 ["dict(P='pq',n=50,sends=10)"]
Random programs for agents P, in random schedules.  Each transition must map to transactions of maGLP that are enabled,
the goals of maGLP must be the images of the goals of madGLP, SO must hold, the two ends of a pair at one agent must be
one local pair, and at the end, after step 4 of pi for the readers that stay, no class of maGLP may be enabled.
The Reduce of maGLP is the original one.  The join is of Lean T3 (both-ends-2026-12-29 of Lean-Grassroots)."""
import random,sys,itertools
sys.setrecursionlimit(20000)
W=lambda v:('W',v); R=lambda v:('R',v); S=lambda f,*a:('S',f)+tuple(a)
NIL=S('[]'); cons=lambda a,b:S('.',a,b)
def lst(xs,t=NIL):
    for x in reversed(xs): t=cons(x,t)
    return t
isv=lambda t:t[0] in'WRN'   # N: a global name in a message, ('N',kind,agent,index)
def walk(t):
    st=[t]
    while st:
        t=st.pop()
        if t[0]=='S': st.extend(reversed(t[2:]))
        else: yield t
def mp(t,f):
    if t[0]=='S': return t[:2]+tuple(mp(x,f) for x in t[2:])
    return f(t)
# --- program: heads and bodies with named variables
import re
def parse(s):
    toks=re.findall(r"[A-Za-z_][A-Za-z_0-9]*\??|[\[\]\(\),|]",s); pos=[0]; anon=itertools.count()
    def term():
        t=toks[pos[0]]; pos[0]+=1
        if t=='[':
            xs=[]
            if toks[pos[0]]==']': pos[0]+=1; return NIL
            while True:
                xs.append(term()); d=toks[pos[0]]; pos[0]+=1
                if d==',': continue
                if d=='|': tl=term(); assert toks[pos[0]]==']'; pos[0]+=1; return lst(xs,tl)
                assert d==']'; return lst(xs)
        if t=='_': return W('_%d'%next(anon))
        if t[0].isupper(): return R(t[:-1]) if t.endswith('?') else W(t)
        if pos[0]<len(toks) and toks[pos[0]]=='(':
            pos[0]+=1; xs=[]
            while True:
                xs.append(term()); d=toks[pos[0]]; pos[0]+=1
                if d==')': return S(t,*xs)
        return S(t)
    out=[]
    while pos[0]<len(toks):
        out.append(term())
        if pos[0]<len(toks): assert toks[pos[0]]==',',toks[pos[0]:]; pos[0]+=1
    return out
PROG=[]
for l in """
agent(ch(U,V?),ch(N,O?)) :- d(U?,N?,V,O,[]).
d([newpair|U],N,V?,O?,St) :- d(U?,N?,V,O,[w(X),r(X?)|St?]).
d([send(Q)|U],N,V?,[msg(Q?,H?)|O?],[H|St]) :- d(U?,N?,V,O,St?).
d([fill|U],N,V?,O?,[w(a)|St]) :- d(U?,N?,V,O,St?).
d([fillf|U],N,V?,O?,[w(f(Y?))|St]) :- d(U?,N?,V,O,[w(Y)|St?]).
d([fillg|U],N,V?,O?,[w(f(Y))|St]) :- d(U?,N?,V,O,[r(Y?)|St?]).
d([alias|U],N,V?,O?,[w(Y?),r(Y)|St]) :- d(U?,N?,V,O,St?).
d([open|U],N,V?,O?,[r(f(Y))|St]) :- d(U?,N?,V,O,[r(Y?)|St?]).
d([wait|U],N,V?,O?,[r(Y)|St]) :- k(Y?), d(U?,N?,V,O,St?).
d([rot|U],N,V?,O?,[A,B|St]) :- d(U?,N?,V,O,[B?,A?|St?]).
d([rot3|U],N,V?,O?,[A,B,C|St]) :- d(U?,N?,V,O,[B?,C?,A?|St?]).
d([pack|U],N,V?,O?,[A,B|St]) :- d(U?,N?,V,O,[p(A?,B?)|St?]).
d([unpack|U],N,V?,O?,[p(A,B)|St]) :- d(U?,N?,V,O,[A?,B?|St?]).
d([ask|U],N,[q(X)|V?],O?,St) :- d(U?,N?,V,O,[r(X?)|St?]).
d([give|U],N,[A?|V?],O?,[A|St]) :- d(U?,N?,V,O,St?).
d([take(X)|U],N,V?,O?,St) :- d(U?,N?,V,O,[r(X?)|St?]).
d([inner|U],N,V?,O?,[w(h(Z?,Z))|St]) :- d(U?,N?,V,O,St?).
d(U,[msg(_,H)|N],V?,O?,St) :- d(U?,N?,V,O,[H?|St?]).
d(U,[pending_link(L,_)|N],V?,O?,St) :- auth(L?), d(U?,N?,V,O,St?).
k(a). 
k(f(Y)) :- k(Y?).
k(h(X,Y)) :- k(X?), k(Y).
k(b).
""".strip().split('\n'):
    l=l.strip().rstrip('.')
    h,_,b=l.partition(':-'); PROG.append((parse(h)[0],parse(b)))
def match(g,h):
    """writer mgu: ('ok',s)|('susp',W)|('fail',)"""
    s={};wt=set();fail=False;st=[(g,h)]
    while st:
        a,b=st.pop()
        if b[0]=='W':
            if a[0]=='W': fail=True
            else: s[b[1]]=a
        elif a[0]=='W': s[a[1]]=b
        elif a[0]=='R':
            if b[0]=='S': wt.add(a[1])
            else: fail=True
        elif b[0]=='R': fail=True
        else:
            if a[1]!=b[1] or len(a)!=len(b): fail=True
            else: st.extend(zip(a[2:],b[2:]))
    if fail: return('fail',)
    if wt: return('susp',wt)
    return('ok',s)
def close(t,s,seen=()):
    def f(x):
        if x[0]=='R' and x[1] in s:
            if x[1] in seen: raise Cyclic()
            return close(s[x[1]],s,seen+(x[1],))
        return x
    return mp(t,f)
class Cyclic(Exception): pass
def reduce_goal(g,new):
    """first applicable clause; returns ('ok',k,B,s,ren)|('susp',W)|('fail',)"""
    ws=set()
    for k,(h,b) in enumerate(PROG):
        if h[1]!=g[1] or len(h)!=len(g): continue
        m=match(g,mp(h,lambda x:(x[0],('c',x[1]))))
        if m[0]=='ok':
            ren={}
            def rn(x):
                n=x[1]
                if n not in ren: ren[n]=new()
                return(x[0],ren[n])
            hh=mp(h,rn); m=match(g,hh)
            return('ok',k,[mp(x,rn) for x in b],m[1])
        if m[0]=='susp': ws|=m[1]
    return('susp',ws) if ws else('fail',)
class Ag:
    def __init__(s):
        s.A=[(0,S('agent0'))];s.S=[];s.F=[];s.W={};s.U={};s.M=[];s.H={'hold':{},'heldreq':{},'heldasg':{},'gone':set(),'endheld':set(),'kept':{}};s.D=set();s.started=False;s.ng=1;s.ni=1;s.cc=0
class Mad:
    def __init__(s,P,rng):
        s.P=P;s.a={p:Ag() for p in P};s.rng=rng;s.nv=0;s.nu={};s.owner={}
        s.asg={}      # assignments of r' : reader -> term
        s.namev={}               # name -> variable it was allocated for (polarity, pair)
        s.log=[]; s.isgoalwriter=None
        # maGLP
        s.G={p:{0:S('agent0')} for p in P};s.sig={p:{} for p in P};s.comm=0;s.stats={}
        s.cls=None
    def new(s,p):
        s.nv+=1;v=s.nv;s.nu[v]=v;s.owner[v]=p;return v
    # images
    def img(s,t):
        def f(x):
            if x[0]=='N': x=s.namev[x]
            if x[0]=='W': return W(s.nu[x[1]])
            return R(s.nu[x[1]])
        return mp(t,f)
    def record(s,v,t):
        X=s.nu[v];T=s.img(t);assert X not in s.asg,('twice',X)
        s.asg[X]=T
        s.acyc()
        return X,T
    def acyc(s):
        col={}
        def go(v):
            col[v]=1
            for x in walk(s.asg[v]):
                y=x[1]
                if y in s.asg and x[0]=='R' or (y in s.asg):
                    if col.get(y)==1: raise Cyclic()
                    if y not in col: go(y)
            col[v]=2
        for v in list(s.asg):
            if v not in col: go(v)
    # apply a writers substitution at p
    def apply(s,p,sg,body=()):
        a=s.a[p];mu=lambda t:close(t,sg)
        Rr=[g for g,w in a.S if any(v in sg for v in w)]
        a.S=[((i,mu(t)),w) for (i,t),w in a.S if not any(v in sg for v in w)]
        a.A=[(i,mu(t)) for i,t in a.A+Rr+list(body)];a.F=[(i,mu(t)) for i,t in a.F]
    def spawn(s,p,t):
        a=s.a[p];a.ng+=1;a.A.append((a.ng,t))
    def dropgs(s,p,v):
        a=s.a[p]
        q=lambda g:g[1][1]=='global_send' and g[1][2]==R(v)
        n=len([g for g in a.A if q(g)])+len([g for g in a.S if q(g[0])]);assert n==1,('gs',n)
        a.A=[g for g in a.A if not q(g)];a.S=[g for g in a.S if not q(g[0])]
    def globalize(s,p,q,T):
        a=s.a[p]
        def f(x):
            assert x[0]!='N'
            if x[0]=='W':
                if x[1] in a.U:
                    o,k,_=a.U.pop(x[1]);s.dropgs(p,x[1]);n=('N','w',o,k)
                    assert o!=p
                    s.stat('fwdW')
                    return n
                i=next((un(g[3])[3] for _,g in a.A+[y for y,_ in a.S] if g[1]=='global_send' and s.namev[un(g[3])]==R(x[1])),None)
                if i is None: i=a.ni;a.ni+=1
                else: s.stat('sameIndex')
                assert i not in a.W;a.W[i]=(x[1],q);n=('N','w',p,i);s.namev[n]=x;return n
            for k0,e in a.W.items():
                if e[0]==x[1] and len(e)==3:
                    del a.W[k0];n=('N','r',e[1],e[2]);a.H['gone'].add(n);s.stat('fwdR')
                    a.H['endheld'].discard(n);a.H['kept'].pop(n,None)
                    if e[1]==p:
                        a.H['hold'].setdefault(n,[])
                        if q not in a.H['hold'][n]: a.H['hold'][n].append(q)
                        s.resend(p,n,q);s.stat('fwdOwn')
                    return n
            i=next((k for k,e in a.W.items() if k and len(e)==2 and e[0]==x[1]),None)
            if i is None: i=a.ni;a.ni+=1
            else: s.stat('sameIndex')
            n=('N','r',p,i);s.namev[n]=x
            s.spawn(p,S('global_send',x,n2(n),S(q)));return n
        return mp(T,f)
    def resend(s,p,n,q):
        """the copy addressed to q of a pending value becomes, or is added, undelivered"""
        a=s.a[p]
        for m in a.M:
            if m['k']=='val' and m['n']==n and m['pend']:
                for c in a.M:
                    if c['k']=='val' and c['n']==n and c['to']==q: c['und']=True;return
                a.M.append(dict(m,to=q,und=True));return
    def send(s,p,T,n,q):
        a=s.a[p];t=s.globalize(p,q,T)
        if n is None:
            i=a.ni;a.ni+=1;a.M.append(dict(k='cold',t=t,to=q,ser=i,und=True,held=False,pend=False));return []
        if n[1]=='w':
            v=s.gsv;rec=a.U.pop(v);held=rec[2]!=n[2]
            a.M.append(dict(k='val',n=n,t=t,to=q,und=True,held=held,pend=False))
            return [(p,n,rec[2])] if held else []
        for d in [q]+[h for h in a.H['hold'].get(n,[]) if h!=q]:
            a.M.append(dict(k='val',n=n,t=t,to=d,und=True,held=False,pend=True))
        return []
    def localize(s,q,snd,t):
        a=s.a[q];rep=[]
        def f(x):
            if x[0]!='N': return x
            _,k,o,i=x
            if k=='w':
                if o==q: s.stat('joinHomeW');return W(a.W.pop(i)[0])
                j=s.entry(a,x)
                if j is not None:
                    v=a.W.pop(j)[0];n=('N','r',o,i);s.unhold(a,n);a.H['gone'].add(n);s.gones(q,o,i);s.stat('joinW');return W(v)
            else:
                g=next((g for _,g in a.A+[y for y,_ in a.S] if g[1]=='global_send' and un(g[3])==(x if o==q else ('N','w',o,i)) and g[2][0]=='R'),None)
                if g:
                    s.dropgs(q,g[2][1])
                    if o==q: s.stat('joinHomeR');return g[2]
                    y=next(v for v,e in a.U.items() if (e[0],e[1])==(o,i));del a.U[y]
                    a.H['gone'].add(x);s.gones(q,o,i);s.stat('joinR' if g[2][1]==y else 'joinRval');return g[2]
            v=s.new(q);s.nu[v]=s.nu[s.namev[x][1]]
            if k=='w':
                a.U[v]=(o,i,snd);s.spawn(q,S('global_send',R(v),n2(x),S(o)));return W(v)
            j=a.ni;a.ni+=1;a.W[j]=(v,o,i)
            if snd==o and x in a.H['gone']: a.M.append(dict(k='req',n=x,to=o,und=True,held=False,pend=False));s.stat('reqAgain')
            a.H['gone'].discard(x)
            if snd!=o:
                a.M.append(dict(k='req',n=x,to=o,und=True,held=True,pend=False));rep.append((q,x,snd));a.H['endheld'].add(x)
            return R(v)
        r=mp(t,f);return r,rep
    def unhold(s,a,n):
        """the end n is joined or forwarded: its request, if it is not sent, and an assignment kept for it go"""
        a.M=[m for m in a.M if not(m['k']=='req' and m['n']==n)];a.H['endheld'].discard(n);a.H['kept'].pop(n,None)
    def gones(s,q,o,i):
        for c in 'wr': s.a[q].M.append(dict(k='gone',n=('N',c,o,i),t=None,to=o,und=True,held=False,pend=False))
    def stat(s,k): s.stats[k]=s.stats.get(k,0)+1
    # ---- transitions
    def enabled(s):
        E=[]
        for p in s.P:
            a=s.a[p]
            if not a.started: E.append(('start',p));continue
            if a.A: E.append(('red',p))
            for m in a.M:
                if m['und'] and not m['held'] and s.a[m['to']].started:
                    if m['k']=='val' and m['n'][1]=='r':
                        b=s.a[m['to']]
                        if not(s.entry(b,m['n']) or m['n'] in b.H['gone']): continue
                    E.append(('send',p,m))
        return E
    def entry(s,b,n):
        for j,e in b.W.items():
            if len(e)==3 and (e[1],e[2])==(n[2],n[3]): return j
    def step(s,e):
        img0=None;main=None;reps=[];p=e[1];a=s.a[p]
        if e[0]=='start':
            a.started=True;u,v,n,o=[s.new(p) for _ in'uvno']
            ag=S('agent',S('ch',R(u),W(v)),S('ch',R(n),W(o)));a.A=[(1,ag),(2,S('person',R(v),W(u))),(3,S('send_to_net',R(o)))];a.ng=3
            a.W[0]=(n,)
            s.G[p]={1:ag,2:S('person',R(v),W(u)),3:S('network',R(o),W(n))}
        elif e[0]=='input':
            _,p,X,T=e;s.stat('input')
            sw=mp(T,lambda x:('R' if x[0]=='W' else 'W',x[1]))
            a.F=[(i,mp(t,lambda x:sw if x==W(X) else x) if t[1]=='person' else t) for i,t in a.F]
            a.A=[(i,mp(t,lambda x:sw if x==W(X) else x) if t[1]=='person' else t) for i,t in a.A]
            iX=s.nu[X];i,g=next((i,g) for i,g in s.G[p].items() if g[1]=='person');assert W(iX) in list(walk(g))
            s.G[p][i]=mp(g,lambda x:sw if x==W(iX) else x)
            x,t=s.record(X,T);s.sig[p][x]=t
            s.apply(p,{X:T})
        elif e[0]=='red': reps=s.red(p)
        elif e[0]=='send': reps=s.dsend(p,e[2])
        for r in reps: s.report(*r)
        s.finish()
    def report(s,p,n,snd):
        s.stat('report');a=s.a[p];N=a.W[0][0];N1=s.new(p);t=cons(S('pending_link',n2(n),S(snd)),R(N1))
        x,T=s.record(N,t);s.sig[p][x]=T;a.W[0]=(N1,);s.apply(p,{N:t});s.netw(p,s.nu[N],N1)
    def netw(s,p,N,N1):
        i,g=next((i,g) for i,g in s.G[p].items() if g[1]=='network');assert g[3]==W(N);s.G[p][i]=g[:3]+(W(N1),)
    def red(s,p):
        a=s.a[p];i,g=a.A.pop(0);f=g[1]
        if f=='global_send':
            t=g[2]
            if t[0]=='R': a.S.append(((i,g),{t[1]}));return []
            n=un(g[3]);s.gsv=None
            if n[1]=='w': s.gsv=next(v for v,r in a.U.items() if (r[0],r[1])==(n[2],n[3]))
            return s.send(p,t,n,g[4][1])
        if f=='send_to_net':
            t=g[2]
            if t[0]=='R': a.S.append(((i,g),{t[1]}));return []
            if t==NIL: return []
            m=t[2]
            if m[0]=='R' or m[2][0]=='R': a.S.append(((i,g),{(m if m[0]=='R' else m[2])[1]}));return []
            s.send(p,m,None,m[2][1]);a.A.append((i,S('send_to_net',t[3])));return []
        r=reduce_goal(g,lambda:s.new(p))
        if r[0]=='susp': a.S.append(((i,g),r[1]));s.stat('susp');return []
        if r[0]=='fail': a.F.append((i,g));return []
        _,k,B,sg=r;s.stat('clause%d'%k);gw={x[1] for x in walk(g) if x[0]=='W'};mu=lambda t:close(t,sg)
        ig=s.G[p][i];assert s.img(g)==ig
        # maGLP reduce of the image with the same renamed clause
        h,b=PROG[k];nv=s.nv
        r2=None
        for kk in range(len(PROG)):
            m=match(ig,mp(PROG[kk][0],lambda x:(x[0],('c',x[1])))) if PROG[kk][0][1]==ig[1] and len(PROG[kk][0])==len(ig) else('fail',)
            if m[0]=='ok': assert kk==k;break
        else: assert 0,'no clause'
        # rebuild the renaming: variables of B and of the terms
        ren={}
        hh=[None]
        for v,t in sg.items(): pass
        sg2={}
        for v,t in sg.items():
            sg2[s.nu[v]]=s.img(t)
        for v in sg2:
            close(sg2[v],sg2,(v,))
        tau={v:close(sg2[s.nu[v]],sg2) for v in gw if v in sg}
        B2=[close(s.img(t),sg2) for t in B]
        del s.G[p][i];nb=[];auth=[]
        for t,t2 in zip(B,B2):
            if t[1]=='auth': auth.append(mu(t)[2]);continue
            a.ng+=1;nb.append((a.ng,t));s.G[p][a.ng]=t2
        vals={v:mu(sg[v]) for v in gw if v in sg}
        s.apply(p,sg,nb)
        for v,t in vals.items():
            x,T=s.record(v,t);s.sig[p][x]=T
            assert T==tau[v],('assignment',T,tau[v])
        reps=[]
        for L in auth: reps+=s.authorise(p,un(L))
        return reps
    def authorise(s,p,n):
        a=s.a[p];s.stat('auth')
        if n in a.H['heldreq']:
            Q=a.H['heldreq'][n];r=Q.pop(0);hs=a.H['hold'].setdefault(n,[])
            if r not in hs: hs.append(r)
            s.resend(p,n,r)
            if Q: return [(p,n,Q[0])]
            del a.H['heldreq'][n];return []
        if n in a.H['heldasg']:
            snd,t=a.H['heldasg'].pop(n)
            return s.applyval(p,n,snd,t)
        for m in a.M:
            if m['k'] in('req','val') and m['held'] and m['n']==n:
                m['held']=False
                if m['k']=='req' and n in a.H['endheld']:
                    a.H['endheld'].discard(n)
                    if n in a.H['kept']: s.stat('keptapplied');return s.applyval(p,n,*a.H['kept'].pop(n))
                return []
        s.stat('nothingHeld');return []
    def applyval(s,q,n,snd,t):
        b=s.a[q]
        if n[1]=='w': j=n[3]
        else: j=s.entry(b,n);b.H['gone'].add(n);b.M.append(dict(k='ack',n=n,to=snd,und=True,held=False,pend=False))
        v=b.W.pop(j)[0]
        u,rep=s.localize(q,snd,t)
        s.apply(q,{v:u});s.stat('val');return rep
    def dsend(s,p,m):
        a=s.a[p];q=m['to'];b=s.a[q];k=m['k']
        if m['pend']: m['und']=False
        else: a.M=[x for x in a.M if x is not m]
        if k=='cold':
            s.stat('cold');im=s.img(m['t'])
            i,g=next((i,g) for i,g in s.G[p].items() if g[1]=='network')
            xs=[];t=g[2];found=False;pre=[]
            while True:
                assert t[0]=='S' and t[1]=='.' and t[2][2][0]=='S',t
                if t[2]==im: s.G[p][i]=g[:2]+(lst(pre,t[3]),)+g[3:];break
                pre.append(t[2]);t=t[3]
            N=b.W[0][0];u,rep=s.localize(q,p,m['t']);N1=s.new(q);b.W[0]=(N1,)
            c=cons(u,R(N1));x,T=s.record(N,cons(m['t'],R(N1)));assert T==cons(im,R(N1));s.sig[q][x]=T;s.apply(q,{N:c});s.netw(q,s.nu[N],N1);return rep
        n=m['n']
        if k=='gone':
            if n[1]=='w':
                if len(b.W.get(n[3],()))==2: del b.W[n[3]];s.stat('goneW')
            else:
                g=next((g for _,g in b.A+[y for y,_ in b.S] if g[1]=='global_send' and un(g[3])==n),None)
                if g: assert g[2][0]=='R';s.dropgs(q,g[2][1]);s.stat('goneR')
            return []
        if k=='val':
            if n[1]=='w':
                if b.W[n[3]][1]!=p: b.H['heldasg'][n]=(p,m['t']);s.stat('heldW');return [(q,n,p)]
                return s.applyval(q,n,p,m['t'])
            if s.entry(b,n) is None: s.stat('stale');return []
            if n in b.H['endheld']:
                s.stat('kept');b.H['kept'].setdefault(n,(p,m['t']));return []
            return s.applyval(q,n,p,m['t'])
        if k=='req':
            s.stat('req')
            alive=any(x['k']=='val' and x['n']==n for x in b.M) or any(g[1][1]=='global_send' and un(g[1][3])==n for g in b.A+[y for y,_ in b.S])
            if not alive: s.stat('closedreq');return []
            if p in b.H['hold'].get(n,[]): s.resend(q,n,p);s.stat('rereq');return []
            Q=b.H['heldreq'].setdefault(n,[])
            if p in Q: return []
            Q.append(p);return [(q,n,p)] if len(Q)==1 else []
        if k=='ack':
            V=next(x for x in b.M if x['k']=='val' and x['n']==n)
            b.M=[x for x in b.M if not(x['k']=='val' and x['n']==n)]
            for x in walk(V['t']):
                if x[0]=='N' and x[1]=='r' and x[2]==q:
                    h=b.H['hold'].setdefault(x,[])
                    if p not in h: h.append(p)
                    s.resend(q,x,p)
            return []
    # ---- pi, step 3, and the check of claim 1
    def goals(s,p):
        a=s.a[p];gs={}
        for i,t in a.A+[g for g,_ in a.S]+a.F:
            if t[1]=='global_send': continue
            gs[i]=t
        if a.started:
            cc=[m['t'] for m in sorted((m for m in a.M if m['k']=='cold'),key=lambda m:m['ser'])]
            i=next((i for i,g in gs.items() if g[1]=='send_to_net'),None)
            tl=gs[i][2] if i else NIL
            gs[3]=S('network',lst(cc,tl),W(a.W[0][0]))
        return gs
    def finish(s):
        while True:
            n=0
            for q in s.P:
                gs=s.goals(q)
                assert set(gs)==set(s.G[q]),(q,set(gs),set(s.G[q]))
                for i in gs:
                    def rec(c,t):
                        nonlocal n
                        if t[0]=='R' and t!=s.img(c):
                            own=[r for r in s.P if t[1] in s.sig[r]];assert len(own)==1,('not pending',t,c)
                            T=s.sig[own[0]].pop(t[1]);n+=1;s.stat('comm' if own[0]==q else 'commpq');return T
                        if t[0]=='S' and c[0]=='S':
                            assert t[1]==c[1] and len(t)==len(c),(c,t);return t[:2]+tuple(rec(x,y) for x,y in zip(c[2:],t[2:]))
                        return t
                    s.G[q][i]=rec(gs[i],s.G[q][i])
            if not n: break
        for q in s.P:
            for i,g in s.goals(q).items(): assert s.img(g)==s.G[q][i],(q,i,s.img(g),s.G[q][i])
        # the two ends of a pair at one agent are one local pair
        for q in s.P:
            H={}
            for i,g in s.goals(q).items():
                for x in walk(g):
                    if x[0]!='N': assert H.setdefault(s.nu[x[1]],x[1])==x[1],('two pairs',q,x)
        # SO of maGLP
        seen=set()
        for q in s.P:
            for t in list(s.G[q].values()):
                for x in walk(t): assert x not in seen,('SO',x);seen.add(x)
        sg={k:v for q in s.P for k,v in s.sig[q].items()};todo=[x for x in seen if x[0]=='R']
        while todo:   # the terms of the pending assignments
            x=todo.pop()
            if x[1] in sg:
                for y in walk(sg.pop(x[1])):
                    assert y not in seen,('SO',y);seen.add(y);todo+=[y] if y[0]=='R' else []
    def live_end(s):
        """step 4 for a run that has ended, and then no class of maGLP is enabled in its image"""
        def f(x):
            while x[0]=='R':
                own=[r for r in s.P if x[1] in s.sig[r]]
                if not own or s.sig[own[0]][x[1]][0]!='R': break
                x=s.sig[own[0]].pop(x[1]);s.stat('step4')
            return x
        for q in s.P:
            for i in s.G[q]: s.G[q][i]=mp(s.G[q][i],f)
        for q in s.P:
            for i,g in s.G[q].items():
                if g[1] not in('person','network'):
                    assert reduce_goal(g,lambda:0)[0]!='ok',('reduce',q,g)
                for x in walk(g):
                    if x[0]=='R': assert not any(x[1] in s.sig[r] for r in s.P),('comm',q,x,g)
                if g[1]=='network':
                    assert not(g[2][0]=='S' and g[2]!=NIL and g[2][2][0]=='S' and g[2][2][2][0]=='S'),('cold',g)
n2=lambda n:S('name',S(n[1]),S(n[2]),S(n[3])); un=lambda t:('N',t[2][1],t[3][1],t[4][1])
CM=['newpair','send','fill','fillf','fillg','alias','open','wait','rot','rot3','pack','unpack','ask','give','take','inner']
def run(seed,P='pqr',n=30,sends=6):
    rng=random.Random(seed);m=Mad(P,rng);left=n;hist=0
    while True:
        E=m.enabled()
        ins=[]
        if left>0:
            for p in P:
                if not m.a[p].started: continue
                g=next((t for i,t in m.a[p].F+m.a[p].A if t[1]=='person'),None)
                if g is None: continue
                U=g[3]
                ws=[x[1] for x in walk(g[2]) if x[0]=='W']
                ins.append((p,U,ws))
        if not E and not ins: break
        if ins and (not E or rng.random()<0.15):
            p,U,ws=rng.choice(ins);left-=1
            if ws and rng.random()<.5:
                X=rng.choice(ws);v=m.new(p);T=rng.choice([S('a'),S('f',S('a')),R(v),S('f',R(v)),S('f',W(v))]);e=('input',p,X,T)
            else:
                u=U
                while u[0]=='S': u=u[3]
                c=rng.choice(CM+['send']*sends+['newpair']*2);q=rng.choice(P);y=m.new(p)
                C=S('send',S(q)) if c=='send' else S('take',R(y)) if c=='take' else S(c)
                y2=m.new(p);e=('input',p,u[1],cons(C,R(y2)))
        else: e=rng.choice(E)
        try: m.step(e)
        except Cyclic: return m,'cyclic'
        hist+=1
        if hist>4000: return m,'long'
    m.live_end();return m,'end'
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2]);tot={};res={}
    kw=eval(sys.argv[3]) if len(sys.argv)>3 else {}
    for sd in range(a,b):
        try: m,r=run(sd,**kw)
        except AssertionError as x: print('seed',sd,'FAIL',str(x)[:600]);res['FAIL']=res.get('FAIL',0)+1;continue
        res[r]=res.get(r,0)+1
        for k,v in m.stats.items(): tot[k]=tot.get(k,0)+v
    print(res);print(dict(sorted(tot.items())))
