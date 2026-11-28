import pandas as pd, numpy as np
from load import load
d=load(); O='out/tables/'
d['grp']=d.cond
LENS=[('10 min',600),('30 min',1800),('1 h',3600),('2 h',7200),('4 h',14400),('8 h',28800)]
rows=[]
for cond,g in d.groupby('grp'):
    u=g.usable.values.astype(float); n=len(u); tot=100*u.mean(); cs=np.concatenate([[0],np.cumsum(u)])
    for lab,L in LENS:
        if L>n*0.6: continue
        st=np.arange(0,n-L+1,60); est=100*(cs[st+L]-cs[st])/L; dev=est-tot
        rows.append({'condition':cond,'recorded_h':round(n/3600,2),'overall_usable_pct':round(tot,1),'pilot_length':lab,'pilot_s':L,'windows':len(st),
          'p5_pct':round(np.percentile(est,5),1),'p50_pct':round(np.percentile(est,50),1),'p95_pct':round(np.percentile(est,95),1),
          'min_pct':round(est.min(),1),'max_pct':round(est.max(),1),
          'within_3pp_pct':round(100*np.mean(np.abs(dev)<=3),1),'within_5pp_pct':round(100*np.mean(np.abs(dev)<=5),1),'within_10pp_pct':round(100*np.mean(np.abs(dev)<=10),1)})
W=pd.DataFrame(rows);W.to_csv(O+'pilot_window_ranges.csv',index=False)
pd.set_option('display.width',250);print(W.to_string(index=False))
# separation: can a pilot tell gloves from bare? share of windows where bare window > glove p95 etc. -> overlap of distributions per length
sep=[]
for lab,L in LENS[:4]:
    e={}
    for cond,g in d.groupby('grp'):
        u=g.usable.values.astype(float);cs=np.concatenate([[0],np.cumsum(u)]);st=np.arange(0,len(u)-L+1,60);e[cond]=100*(cs[st+L]-cs[st])/L
    for a,b in [('bare hands','cotton gloves'),('cotton gloves','black nitrile')]:
        rng=np.random.default_rng(1);x=rng.choice(e[a],20000);y=rng.choice(e[b],20000)
        sep.append({'pilot_length':lab,'higher':a,'lower':b,'prob_correct_order_pct':round(100*np.mean(x>y),1)})
S=pd.DataFrame(sep);S.to_csv(O+'pilot_condition_ordering.csv',index=False);print(S)
# sessions funnel
ss=d.groupby(['session','date','grp']).agg(seconds=('usable','size'),usable_pct=('usable','mean')).reset_index();ss.usable_pct=(100*ss.usable_pct).round(1)
ss.to_csv(O+'usable_by_session.csv',index=False)
b=ss[ss.grp=='bare hands'];print('bare sessions',len(b));print(b.sort_values('seconds').to_string(index=False))
