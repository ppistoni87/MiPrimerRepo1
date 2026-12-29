# precios USD/MTok: in, write1h, hit, out  (platform.claude.com pricing, leido 2026-12-29)
P={"Opus 5.6":(4,8,.20,20),"Sonnet 5.6":(2,4,.10,10),"Haiku 5.5":(.10,.20,.01,.50),"Haiku 4.5":(1,2,.10,5)}
AG,IN,OUT,STAT,D=10,6000,800,5000,30
for m in (1,5):
    n=AG*(1440//m)*D
    print(f"ciclo {m} min: {n:,} llamadas; {n*IN/1e6:,.1f} MTok in; {n*OUT/1e6:,.2f} MTok out")
    for k,(i,w,h,o) in P.items():
        a=n*(IN*i+OUT*o)/1e6
        c=(AG*STAT*w+(n-AG)*STAT*h+n*(IN-STAT)*i+n*OUT*o)/1e6
        t=n*(IN*i+3000*o)/1e6
        assert abs(a-(n*IN/1e6*i+n*OUT/1e6*o))<1e-6
        print(f"  {k:10} sin cache {a:9,.0f}  cache {c:9,.0f}  sin cache y 3k out {t:9,.0f}  %capital/mes {c/10:.0f}%")
print("Alternativo (tokens acumulados por corrida)")
R={"diaria":(30,150_000,10_000,10),"semanal":(4.33,600_000,40_000,30),"evento":(20,30_000,3_000,0)}
for k,(i,w,h,o) in P.items():
    tot=0;det=[]
    for r,(n,x,y,s) in R.items():
        c=n*(x*i+y*o)/1e6; tot+=c; det.append(f"{r} {c:.2f}")
    s=sum(n*q for n,_,_,q in R.values())*10/1000
    print(f"  {k:10} tokens {tot:7.2f} batch {tot/2:7.2f} busquedas {s:.2f} total {tot+s:7.2f} x3 {3*(tot+s):7.2f} |",", ".join(det))
