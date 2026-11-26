import random, statistics as st
NSTEP=132
def step(p): return (2 if p<1/3 else (1 if p<2/3 else .667))/NSTEP
# real 3-month counts (mempool.space, fetched 25 Nov 2026), total 13,512
real={'Foundry USA':3429,'AntPool':2712,'F2Pool':2171,'ViaBTC':1207,'SpiderPool':965,'MARA Pool':705,'SECPOOL':570,'Luxor':547,'OCEAN':423,'Braiins Pool':209,'CloverPool':139,'Binance Pool':139,'NiceHash':97,'TrustPool':96,'Unknown':31,'Poolin':29,'WhitePool':27,'ULTIMUSPOOL':6,'Solo CK':6,'Braiins Solo':2,'FutureBit Apollo Solo':1,'Mining-Dutch':1}
T=sum(real.values()); assert T==13512
def scen(datum_frac):
    # returns list of (name, weight, class) ; class: 'M' miner-built, 'H' pool-built, 'U' unknown
    out=[]
    for n,c in real.items():
        if n=='OCEAN':
            out.append(('OCEAN (DATUM)',c*datum_frac,'M')); out.append(('OCEAN (pool template)',c*(1-datum_frac),'H'))
        elif n=='FutureBit Apollo Solo': out.append((n,c,'M'))
        elif n=='Unknown': out.append((n,c,'U'))
        else: out.append((n,c,'H'))
    return out
def demo():
    P=[['Foundry',.252,'H'],['AntPool',.2,'H'],['SECPOOL',.039,'H'],['Braiins',.018,'H'],['CloverPool',.008,'H'],['Poolin',.004,'H'],['F2Pool',.171,'H'],['ViaBTC',.09,'H'],['SpiderPool',.062,'H'],['MARA',.053,'H'],['Luxor',.049,'H'],['OCEAN (DATUM)',.0344,'M'],['OCEAN',.0056,'S'],['solo',.011,'M'],['DMND',.003,'M']]
    return [(a,b,c) for a,b,c in P]
def battle(pools,rng):
    names=[p[0] for p in pools]; w=[p[1] for p in pools]; cls={p[0]:p[2] for p in pools}
    p=0;b=0;mb=0;unk=0;cnt={}
    while p<1 and p>-.4 and b<20000:
        n=rng.choices(names,w)[0]; b+=1; c=cls[n]
        if c=='S': continue
        if c=='U': unk+=1; continue
        if c=='M': mb+=1; p-=step(p)
        else: cnt[n]=cnt.get(n,0)+1; p+=step(p)
    return b, p<=-.4, mb, unk, max(cnt,key=cnt.get) if cnt else None
def rank(h,won):
    if won: return 'Victory'
    return 'Last stand' if h>=190 else 'Hard-fought loss' if h>=150 else 'Fighting retreat' if h>=110 else 'Rout'
def run(label,pools,N=20000,seed=1):
    rng=random.Random(seed); L=[];W=0;R={};MB=[];F={}
    for _ in range(N):
        b,won,mb,unk,top=battle(pools,rng); L.append(b); W+=won; MB.append(mb)
        r=rank(b,won); R[r]=R.get(r,0)+1; F[top]=F.get(top,0)+1
    msh=sum(x[1] for x in pools if x[2]=='M')/sum(x[1] for x in pools)
    L.sort()
    print(f"\n## {label}\nminer-built share {msh*100:.2f}% | battles {N}")
    print(f"length blocks: min {L[0]} median {st.median(L)} mean {st.mean(L):.1f} p95 {L[int(.95*N)]} max {L[-1]}  (~{st.median(L)/144:.2f} days median)")
    print(f"miner wins: {W} ({W/N*100:.3f}%) | miner blocks per battle mean {st.mean(MB):.2f}")
    print("ranks:", {k:f"{v/N*100:.1f}%" for k,v in sorted(R.items(),key=lambda x:-x[1])})
    print("flag:", {k:f"{v/N*100:.1f}%" for k,v in sorted(F.items(),key=lambda x:-x[1])[:4]})
for lab,pl in [("A strict: only FutureBit Apollo solo counts as proven",scen(0)),
               ("B OCEAN 25% DATUM",scen(.25)),("C OCEAN 50% DATUM",scen(.5)),("D all OCEAN counted as miner-built",scen(1)),
               ("E prototype demo shares",demo())]:
    run(lab,pl)
# what share would miners need for a 1% / 10% win chance with current rules?
print("\n## win chance vs miner-built share (current rules)")
for f in [.05,.10,.15,.20,.25,.30,.35]:
    pools=[('M',f,'M'),('H',1-f,'H')];rng=random.Random(7);N=4000
    w=sum(battle(pools,rng)[1] for _ in range(N)); print(f"{f*100:.0f}% miner-built -> miners win {w/N*100:.1f}% of battles")

print("\n## win chance at higher shares (current rules)")
for f in [.45,.5,.55,.6,.65]:
    pools=[('M',f,'M'),('H',1-f,'H')];rng=random.Random(9);N=3000
    w=sum(battle(pools,rng)[1] for _ in range(N)); print(f"{f*100:.0f}% miner-built -> miners win {w/N*100:.1f}%")

print("\n## who takes the flag depends on grouping (scenario C)")
groups={
 'prototype "AntPool & friends" (AntPool+SECPOOL+Braiins+CloverPool+Poolin+Luxor)':{'AntPool','SECPOOL','Braiins Pool','CloverPool','Poolin','Luxor'},
 'b10c 2024 links only (AntPool+Poolin+Binance Pool)':{'AntPool','Poolin','Binance Pool'},
}
for gl,g in groups.items():
    pools=[( 'GROUP' if n in g else n,w,c) for n,w,c in scen(.5)]
    agg={}
    for n,w,c in pools: agg[(n,c)]=agg.get((n,c),0)+w
    pools=[(n,w,c) for (n,c),w in agg.items()]
    rng=random.Random(3);F={};N=10000
    for _ in range(N):
        top=battle(pools,rng)[4];F[top]=F.get(top,0)+1
    print(gl,'->',{('AntPool group' if k=='GROUP' else k):f"{v/N*100:.1f}%" for k,v in sorted(F.items(),key=lambda x:-x[1])[:3]})

print("\n## alternative rule: one battle = 144 blocks (about a day); miners win if miner-built blocks beat a target")
import math
for lab,f in [("B 0.79%",.0079),("C 1.57%",.0157),("D 3.14%",.0314)]:
    rng=random.Random(11);N=20000;cnts=[sum(1 for _ in range(144) if rng.random()<f) for _ in range(N)]
    mean=st.mean(cnts)
    for tgt in [2,3,4,5,6,8]:
        print(f"{lab}: mean {mean:.2f} miner blocks/day, win if >= {tgt}: {sum(c>=tgt for c in cnts)/N*100:.1f}% of days")
