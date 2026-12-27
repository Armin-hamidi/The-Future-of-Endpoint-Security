"""Deterministic analytical sensitivity calculations; no endpoint or product testing."""
import csv, pathlib, sys, platform, math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=pathlib.Path(__file__).resolve().parents[1]
(root/'data').mkdir(exist_ok=True); (root/'figures').mkdir(exist_ok=True)
def write(name, rows):
    with (root/'data'/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def ppv(p,t,f): return p*t/(p*t+(1-p)*f)
rows=[]
for p in (.0001,.001,.01,.05):
 for f in (.0001,.001,.01,.05):
  n=1_000_000; t=.95; tp=n*p*t; fp=n*(1-p)*f
  rows.append(dict(prevalence=p,tpr=t,fpr=f,expected_tp=round(tp,6),expected_fp=round(fp,6),expected_fn=round(n*p*(1-t),6),precision=round(ppv(p,t,f),8)))
write('precision_sensitivity.csv',rows)
cor=[]
for q in (.0001,.001,.005,.01):
 for rho in (0,.1,.5,1):
  # Bernoulli signals with equal benign marginal q; correlation rho.
  joint=q*q+rho*q*(1-q); tpr=.9*.9; p=.001
  cor.append(dict(benign_marginal=q,benign_correlation=rho,joint_fpr=round(joint,9),assumed_joint_tpr=tpr,prevalence=p,precision=round(ppv(p,tpr,joint),8)))
write('correlation_sensitivity.csv',cor)
vol=[]
for hosts in (500,5000,20000):
 for rate in (.5,2,10):
  daily=hosts*rate*400*86400/1e9
  vol.append(dict(hosts=hosts,events_per_second_per_host=rate,bytes_per_event=400,daily_GB=daily,retention_days=30,raw_TB_30d=daily*30/1000))
write('telemetry_volume.csv',vol)
queue=[]
for alerts in (100,300,600,1200):
 for minutes in (3,8,15):
  demand=alerts*minutes/60
  queue.append(dict(alerts_per_day=alerts,minutes_per_alert=minutes,demand_hours=demand,productive_hours_per_analyst=6,analysts_required=math.ceil(demand/6)))
write('analyst_workload.csv',queue)
assert abs(ppv(.001,.95,.01)-.0868372943)<1e-8
assert abs((.01**2+.5*.01*.99)-.00505)<1e-12
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'white','axes.labelcolor':'#203044','text.color':'#203044'})
colors=['#176b78','#345995','#9b6545','#777e89']
def save(name):
 plt.tight_layout(); plt.savefig(root/'figures'/name,dpi=220,bbox_inches='tight'); plt.close()
plt.figure(figsize=(7.3,2.9))
for p,c in zip((.0001,.001,.01,.05),colors):
 a=[r for r in rows if r['prevalence']==p]; plt.plot([r['fpr']*100 for r in a],[r['precision']*100 for r in a],marker='o',label=f'Prevalence {p*100:g}%',color=c)
plt.xscale('log'); plt.xlabel('False-positive rate (%)'); plt.ylabel('Precision (%)'); plt.legend(ncol=2,fontsize=8,frameon=False); plt.grid(alpha=.18); save('precision.png')
plt.figure(figsize=(7.3,2.9))
for q,c in zip((.0001,.001,.005,.01),colors):
 a=[r for r in cor if r['benign_marginal']==q]; plt.plot([r['benign_correlation'] for r in a],[r['joint_fpr']*100 for r in a],marker='o',label=f'Marginal FPR {q*100:g}%',color=c)
plt.yscale('log'); plt.xlabel('Correlation of benign alerts (rho)'); plt.ylabel('Joint false-positive rate (%)'); plt.legend(ncol=2,fontsize=8,frameon=False); plt.grid(alpha=.18); save('correlation.png')
plt.figure(figsize=(7.3,2.9))
for n,c in zip((500,5000,20000),colors):
 a=[r for r in vol if r['hosts']==n]; plt.plot([r['events_per_second_per_host'] for r in a],[r['raw_TB_30d'] for r in a],marker='o',label=f'{n:,} endpoints',color=c)
plt.xlabel('Events per second per endpoint'); plt.ylabel('Raw 30-day storage (TB)'); plt.legend(frameon=False,fontsize=8); plt.grid(alpha=.18); save('telemetry.png')
(root/'data'/'execution.txt').write_text(f'Python {sys.version}\nMatplotlib {matplotlib.__version__}\nPlatform {platform.platform()}\n53 deterministic scenario rows; assertions passed. No random seed needed. No product or endpoint telemetry collected.\n')
print('Wrote',len(rows)+len(cor)+len(vol)+len(queue),'scenario rows')
