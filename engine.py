import json,os,random,urllib.request as u
F="abcdefgh"
V=[0,100,320,330,500,900,0]
M=NB=100000
KN=[14,18,31,33,-14,-18,-31,-33]
KI=[15,16,17,1,-1,-15,-16,-17]
BD=[15,17,-15,-17]
RD=[16,-16,1,-1]
QD=BD + RD
A=[0,0,4,8,14,60,120,0]
C=[0,0,0,10,15,10,5,0]
O=[20,25,10,0,0,10,25,20]

P=[[0] * 64 for _ in range(7)]
Q=[[0] * 128 for _ in range(15)]
EG=[0] * 64
for r in range(8):
    for f in range(8):
        i=r * 8 + f
        c=min(f,7 - f) + min(r,7 - r)
        P[1][i]=A[r] + (C[r] if 2 < f < 5 else 0)
        P[2][i],P[3][i],P[5][i],EG[i]=6 * c - 20,4 * c - 8,2 * c - 6,8 * c - 24
        P[4][i]=15 if r == 6 else (5 if r == 0 and 2 < f < 5 else 0)
        P[6][i]=O[f] if r == 0 else max(-50,-15 * r)
        for pc in range(1,15):
            t=pc & 7
            if 0 < t < 6:
                cc=pc >> 3
                sq=(r if cc == 0 else 7 - r) * 16 + f
                v=V[t] + P[t][i]
                Q[pc][sq]=v if cc == 0 else -v

_r=random.Random(20261115)
G=_r.getrandbits
Z=[G(64) for _ in range(2065)]

B=[0] * 128
PL=[]
PI=[-1] * 128
SD=CA=0
CM=[0] * 128
CM[0],CM[7],CM[112],CM[119]=2,1,8,4
ep=-1; HF=0
KS=[4,116]
H=0; HH=[]; U=[]
TT={}
K=[0] * 256
N=L=0; AB=False; NM=True
S=NP=0; BI=[0,0]
ST="rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"

def _del(sq):
    i=PI[sq]
    last=PL.pop()
    PI[sq]=-1
    if i < len(PL):
        PL[i]=last
        PI[last]=i

def _add(sq):
    PI[sq]=len(PL)
    PL.append(sq)

def setp(fen):
    global SD,CA,ep,HF,H,S,NP
    p=fen.split()
    for i in range(128):
        B[i]=0
        PI[i]=-1
    PL.clear()
    r,f=7,0
    for ch in p[0]:
        if ch == "/":
            r -= 1
            f=0
        elif ch.isdigit():
            f += int(ch)
        else:
            pc=" PNBRQK".index(ch.upper()) | (0 if ch.isupper() else 8)
            sq=r * 16 + f
            B[sq]=pc
            _add(sq)
            if pc & 7 == 6:
                KS[pc >> 3]=sq
            f += 1
    SD=0 if p[1] == "w" else 1
    CA=sum(1 << "KQkq".index(c) for c in p[2] if c in "KQkq")
    ep=-1 if p[3] == "-" else (int(p[3][1]) - 1) * 16 + ord(p[3][0]) - 97
    HF=int(p[4]) if len(p) > 4 else 0
    H=Z[1936] if SD else 0
    S=0
    NP=0
    BI[0]=BI[1]=0
    for s in PL:
        pc=B[s]
        H ^= Z[pc*128+s]
        t=pc & 7
        if t == 6:
            continue
        S += Q[pc][s]
        if t != 1:
            NP += V[t]
        if t == 3:
            BI[pc >> 3] += 1
    H ^= Z[1920+CA]
    if ep >= 0:
        H ^= Z[1937+ep]

def atk(q,y):
    b=B
    for d in (-15,-17) if y == 0 else (15,17):
        t=q + d
        if not t & 0x88 and b[t] == (1 if y == 0 else 9):
            return True
    for ds,pt in ((KN,2),(KI,6)):
        for d in ds:
            t=q + d
            if not t & 0x88 and b[t] == (pt | y << 3):
                return True
    for ds,p1,p2 in ((BD,3,5),(RD,4,5)):
        for d in ds:
            t=q + d
            while not t & 0x88:
                pc=b[t]
                if pc:
                    if pc == (p1 | y << 3) or pc == (p2 | y << 3):
                        return True
                    break
                t += d
    return False

def gen(caps=False):
    ms=[]
    ap=ms.append
    us=SD
    d=16 - 32 * us
    st=1 + 5 * us
    k=6 - 5 * us
    for s in PL:
        pc=B[s]
        if pc >> 3 != us:
            continue
        t=pc & 7
        if t == 1:
            r=s >> 4
            o=s + d
            if not B[o]:
                if r == k:
                    for pr in (5,2,4,3):
                        ap(s | o << 7 | pr << 14)
                elif not caps:
                    ap(s | o << 7)
                    if r == st:
                        w=o + d
                        if not B[w]:
                            ap(s | w << 7 | 1 << 17)
            for dd in (d - 1,d + 1):
                to=s + dd
                if to & 0x88:
                    continue
                g=B[to]
                if g and g >> 3 != us:
                    if r == k:
                        for pr in (5,2,4,3):
                            ap(s | to << 7 | pr << 14)
                    else:
                        ap(s | to << 7)
                elif to == ep and ep >= 0:
                    ap(s | to << 7 | 2 << 17)
        elif t == 2 or t == 6:
            for dd in (KN if t == 2 else KI):
                to=s + dd
                if to & 0x88:
                    continue
                g=B[to]
                if not g:
                    if not caps:
                        ap(s | to << 7)
                elif g >> 3 != us:
                    ap(s | to << 7)
            if t == 6 and not caps:
                for j in (2,-2):
                    kt=s + j
                    rt=s + j // 2
                    rf=s + 3 if j > 0 else s - 4
                    if CA & ((1 if j > 0 else 2) << 2 * us) and not B[rt] and not B[kt] and (j > 0 or not B[s - 3]) and B[rf] == 4 + 8 * us and not atk(s,us ^ 1) and not atk(rt,us ^ 1) and not atk(kt,us ^ 1):
                        ap(s | kt << 7 | 4 << 17)
        else:
            dirs=BD if t == 3 else RD if t == 4 else QD
            for dd in dirs:
                to=s + dd
                while not to & 0x88:
                    g=B[to]
                    if not g:
                        if not caps:
                            ap(s | to << 7)
                    else:
                        if g >> 3 != us:
                            ap(s | to << 7)
                        break
                    to += dd
    return ms

def make(m):
    global SD,CA,ep,HF,H,S,NP
    f=m & 127
    t=(m >> 7) & 127
    r=(m >> 14) & 7
    l=(m >> 17) & 7
    p=B[f]
    s=SD
    q=t
    c=B[t]
    if l == 2:
        q=t - 16 if s == 0 else t + 16
        c=B[q]
    U.append((m,c,q,CA,ep,HF,H,S,NP,BI[0] + 3 * BI[1]))
    H ^= Z[p*128+f]
    if c:
        H ^= Z[c*128+q]
    if ep >= 0:
        H ^= Z[1937+ep]
    H ^= Z[1920+CA]
    S -= Q[p][f]
    if c:
        S -= Q[c][q]
        ct=c & 7
        if ct != 1:
            NP -= V[ct]
            if ct == 3:
                BI[c >> 3] -= 1
    B[f]=0
    _del(f)
    if l == 4:
        rf,rt=(f + 3,f + 1) if t > f else (f - 4,f - 1)
        rk=B[rf]
        B[rf]=0
        B[rt]=rk
        H ^= Z[rk*128+rf] ^ Z[rk*128+rt]
        S -= Q[rk][rf]
        S += Q[rk][rt]
        _del(rf)
        _add(rt)
    if c:
        B[q]=0
        if q != t:
            _del(q)
    w=(r | s << 3) if r else p
    B[t]=w
    H ^= Z[w*128+t]
    S += Q[w][t]
    if r:
        NP += V[r] - 100
        if r == 3:
            BI[s] += 1
    if not (c and q == t):
        _add(t)
    if p & 7 == 6:
        KS[s]=t
        CA &= ~(3 if s == 0 else 12)
    CA &= ~(CM[f] | CM[t])
    if l == 1:
        ep=f + (16 if s == 0 else -16)
    else:
        ep=-1
    HF=0 if (p & 7 == 1 or c) else HF + 1
    if ep >= 0:
        H ^= Z[1937+ep]
    H ^= Z[1920+CA]
    SD ^= 1
    H ^= Z[1936]
    HH.append(H)
    if atk(KS[s],SD):
        unmake()
        return False
    return True

def unmake():
    global SD,CA,ep,HF,H,S,NP
    m,c,q,CA,ep,HF,H,S,NP,b=U.pop()
    HH.pop()
    BI[0],BI[1]=b % 3,b // 3
    f=m & 127
    t=(m >> 7) & 127
    r=(m >> 14) & 7
    l=(m >> 17) & 7
    SD ^= 1
    s=SD
    p=(1 | s << 3) if r else B[t]
    B[t]=0
    if not (c and q == t):
        _del(t)
    if l == 4:
        rf,rt=(f + 3,f + 1) if t > f else (f - 4,f - 1)
        B[rf]=B[rt]
        B[rt]=0
        _del(rt)
        _add(rf)
    B[f]=p
    _add(f)
    if c:
        B[q]=c
        if q != t:
            _add(q)
    if p & 7 == 6:
        KS[s]=f

def ev():
    h=min(NP,6200)
    t=6200 - h
    u=KS[0]
    v=KS[1]
    a=(u >> 4) * 8 + (u & 7)
    b=(7 - (v >> 4)) * 8 + (v & 7)
    s=S + (P[6][a] * h + EG[a] * t) // 6200 - (P[6][b] * h + EG[b] * t) // 6200
    s += 30 * ((BI[0] > 1) - (BI[1] > 1))
    return s if SD == 0 else -s

def rep():
    return any(HH[i] == H for i in range(len(HH) - 3,max(0,len(HH) - 1 - HF) - 1,-2))

def odr(ms,p,t=0):
    g=[]
    w=[]
    u=g.append
    v=w.append
    for m in ms:
        if m == t:
            u((1 << 28,m))
            continue
        to=(m >> 7) & 127
        tgt=B[to]
        pr=(m >> 14) & 7
        if pr:
            u(((1 << 26) + V[pr],m))
        elif tgt or ((m >> 17) & 7) == 2:
            u(((1 << 24) + 10 * V[tgt & 7 or 1] - (B[m & 127] & 7),m))
        elif m == K[p * 2]:
            u((5e4,m))
        elif m == K[p * 2 + 1]:
            u((4e4,m))
        else:
            v(m)
    g.sort(reverse=True)
    return [m for _,m in g] + w

def qs(a,b,p):
    global N,AB
    N += 1
    if L and N >= L:
        AB=True
        return 0
    if p >= 96:
        return ev()
    c=atk(KS[SD],SD ^ 1)
    e=-M - 1
    if not c:
        s=ev()
        if s >= b:
            return s
        e=s
        if s > a:
            a=s
    ms=odr(gen(not c),p)
    l=0
    for m in ms:
        if not make(m):
            continue
        l += 1
        s=-qs(-b,-a,p + 1)
        unmake()
        if AB:
            return 0
        if s > e:
            e=s
        if s >= b:
            return s
        if s > a:
            a=s
    if c and l == 0:
        return -M + p
    return e

def nm(d,a,b,ply):
    global N,AB,NM,SD,ep,HF,H
    if ply > 0 and (HF >= 100 or rep()):
        return -30 if ev() > 100 else 0
    if d <= 0 or ply >= 96:
        return qs(a,b,ply)
    N += 1
    if L and N >= L:
        AB=True
        return 0
    e=TT.get(H)
    t=0
    if e is not None:
        t=e[3]
        if e[0] >= d:
            s=e[1] + (ply if e[1] > M - 1000 else -ply if e[1] < -M + 1000 else 0)
            if e[2] == 1 or (e[2] == 2 and s >= b) or (e[2] == 3 and s <= a):
                return s
    ck=atk(KS[SD],SD ^ 1)
    if ck and ply < 32:
        d += 1
    elif d >= 3 and NM and NP and not ck and ev() >= b:
        NM=False
        _e=ep
        SD ^= 1; H ^= Z[1936]
        H ^= Z[1937+ep] if ep >= 0 else 0
        ep=-1; HF += 1; HH.append(H)
        s=-nm(d - 1 - (2 + d // 4),-b,-b + 1,ply + 1)
        HH.pop(); HF -= 1; ep=_e
        SD ^= 1; H ^= Z[1936]
        H ^= Z[1937+_e] if _e >= 0 else 0
        NM=True
        if s >= b:
            return b
    a0=a
    ms=odr(gen(),ply,t)
    l=0
    w=-M - 1
    g=0
    for m in ms:
        q=B[(m >> 7) & 127]
        if not make(m):
            continue
        l += 1
        if l > 3 and d > 2 and not ck and not q and not (m >> 14) & 7 and ((m >> 17) & 7) != 2:
            s=-nm(d - 2,-a - 1,-a,ply + 1)
            if s > a:
                s=-nm(d - 1,-b,-a,ply + 1)
        else:
            s=-nm(d - 1,-b,-a,ply + 1)
        unmake()
        if AB:
            return 0
        if s > w:
            w=s
            g=m
        if s > a:
            a=s
        if a >= b:
            if not B[(m >> 7) & 127] and not (m >> 14) & 7 and K[ply * 2] != m: K[ply * 2 + 1],K[ply * 2]=K[ply * 2],m
            break
    if l == 0:
        return -M + ply if ck else 0
    s=w + (-ply if w > M - 1000 else ply if w < -M + 1000 else 0)
    TT[H]=(d,s,3 if w <= a0 else 2 if w >= b else 1,g)
    return w

def bm():
    global N,AB,L,NM
    ms=[m for m in gen() if make(m) and not unmake()]
    if not ms:
        return None
    ms=odr(ms,0)
    w=ms[0]
    N=0
    AB=False; NM=True
    for d in range(1,65):
        L=0 if d == 1 else NB
        a=-M - 1
        c=w
        for m in ms:
            make(m)
            s=-nm(d - 1,-M - 1,-a,1)
            unmake()
            if AB:
                break
            if s > a:
                a=s
                c=m
        if AB:
            break
        w=c
        if a >= M - 1000:
            break
        ms.remove(w)
        ms.insert(0,w)
    return w

def uci(m):
    f=F[m & 7] + str((m >> 4 & 7) + 1)
    t=F[(m >> 7) & 7] + str((m >> 11 & 7) + 1)
    pr=(m >> 14) & 7
    return f + t + ("pnbrq"[pr - 1] if pr else "")

def pu(u):
    for m in gen():
        if (m & 127) == (ord(u[0]) - 97) + (int(u[1]) - 1) * 16 and ((m >> 7) & 127) == (ord(u[2]) - 97) + (int(u[3]) - 1) * 16 and ((m >> 14) & 7) == (" pnbrq".index(u[4]) if len(u) == 5 else 0):
            return m
    return None

def hist(v):
    global HH
    setp(ST)
    HH=[H]
    for u in v:
        m=pu(u)
        if m is None or not make(m):
            HH=[H]
            return

def post(url,path,body):
    try:
        with u.urlopen(u.Request(url + path,data=json.dumps(body).encode())) as res:
            return json.load(res)
    except Exception as e: raise

def main():
    url=os.environ["MAKEFUN_ENV_URL"]
    while True:
        g=post(url,"/game",{})
        if g["status"] == "done":
            break
        while g["status"] == "your_move":
            setp(g["fen"])
            hist(g["moves"])
            setp(g["fen"])
            m=bm()
            if m is None:
                g=post(url,"/resign",{"game": g["game"]})
                break
            g=post(url,"/move",{"game": g["game"],"move": uci(m)})

if __name__ == "__main__": main()
