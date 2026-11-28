import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
AMB='#F59E0B'; BLU='#2563EB'; BLK='#334155'
W=pd.read_csv('out/tables/pilot_window_ranges.csv'); order=['10 min','30 min','1 h','2 h','4 h','8 h']
fig,ax=plt.subplots(figsize=(8.5,4.3))
for cond,c,off in [('bare hands',BLU,-.15),('cotton gloves',AMB,0),('black nitrile',BLK,.15)]:
    g=W[W.condition==cond].set_index('pilot_length').reindex(order).dropna(); x=np.array([order.index(i) for i in g.index])+off
    ax.vlines(x,g.p5_pct,g.p95_pct,color=c,lw=6,alpha=.8,label=f'{cond} (all {g.recorded_h.iloc[0]:.1f} h: {g.overall_usable_pct.iloc[0]:.1f}%)')
    ax.plot(x,g.p50_pct,'_',color='white',ms=10,mew=2)
    ax.axhline(g.overall_usable_pct.iloc[0],color=c,lw=1,ls=':')
    if cond=='bare hands':
        for xx,r in zip(x,g.itertuples()): ax.text(xx,r.p95_pct+1.5,f'{r.p5_pct:.0f}–{r.p95_pct:.0f}',ha='center',fontsize=8,color=c)
ax.set_xticks(range(len(order))); ax.set_xticklabels(order); ax.set_xlabel('length of the pilot recording'); ax.set_ylabel('usable % the pilot would report')
ax.set_title('What a pilot of each length would have measured (middle 90% of all start times)'); ax.legend(frameon=False,fontsize=8.5,loc='upper right'); ax.set_ylim(0,80)
fig.tight_layout(); fig.savefig('out/figures/fn33_pilot_range_by_length.png',dpi=150); plt.close()
fig,ax=plt.subplots(figsize=(8,3.8))
g=W[W.condition=='bare hands'].set_index('pilot_length').reindex(order); x=np.arange(len(order))
for k,c,lab in [('within_3pp_pct','#93C5FD','within ±3 pp'),('within_5pp_pct',BLU,'within ±5 pp'),('within_10pp_pct','#1E3A8A','within ±10 pp')]:
    ax.plot(x,g[k],'o-',color=c,lw=2,label=lab)
for i,v in enumerate(g.within_5pp_pct): ax.text(i,v-8,f'{v:.0f}%',ha='center',fontsize=8,color=BLU)
ax.set_xticks(x); ax.set_xticklabels(order); ax.set_ylim(0,105); ax.set_ylabel('% of pilots'); ax.set_xlabel('length of the pilot recording')
ax.set_title('Bare hands: how often a pilot lands close to the 18.5-hour value (51.3%)'); ax.legend(frameon=False,fontsize=9,loc='lower right')
fig.tight_layout(); fig.savefig('out/figures/fn33_pilot_accuracy.png',dpi=150); plt.close()
S=pd.read_csv('out/tables/usable_by_session.csv')
fig,ax=plt.subplots(figsize=(8,3.8))
for cond,c in [('bare hands',BLU),('cotton gloves',AMB),('black nitrile',BLK)]:
    g=S[S.grp==cond]; ax.scatter(g.seconds/60,g.usable_pct,s=28,color=c,alpha=.8,label=cond)
ax.set_xscale('log'); ax.set_xlabel('session length (minutes, log scale)'); ax.set_ylabel('usable % in session'); ax.set_ylim(-5,105)
ax.set_title('Short sessions swing from 0% to 100%; long ones settle'); ax.legend(frameon=False,fontsize=9)
fig.tight_layout(); fig.savefig('out/figures/fn33_sessions_funnel.png',dpi=150); plt.close()
