"""Draw the premium vs. loss scatter chart. Needs: pandas, matplotlib."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
mpl.rcParams["font.family"] = ["Inter", "DejaVu Sans"]  # Inter if installed
BG='#fcfcfb';INK='#0b0b0b';SUB='#52514e';BLUE='#2a78d6';GR='#b9b8b2'

def page():
    f=plt.figure(figsize=(10.8,13.5),dpi=100,facecolor=BG); return f
def T(f,x,y,s,z,c=INK,w='regular',**k): return f.text(x/1080,1-y/1350,s,fontsize=z*.72,color=c,fontweight=w,va='top',**k)
d = pd.read_csv(ROOT / "data" / "state_auto_insurance.csv").set_index("state")
d = d.rename(columns={"avg_premium_2011": "p", "collision_loss_2010": "l"})
f=page()
T(f,70,64,'AUTO INSURANCE  |  FIRST LOOK',26,BLUE,'semibold')
T(f,70,112,"Higher premiums don't always\nmean higher collision losses",56,w='bold',linespacing=1.15)
T(f,70,262,'New York drivers paid 40% more than Oklahoma drivers,\nyet collision losses per driver were 16% lower.',30,SUB,linespacing=1.35)
a=f.add_axes([.115,.165,.82,.525],facecolor=BG)
hi=['New York','Oklahoma']; o=d.drop(hi)
a.scatter(o.p,o.l,s=130,color=GR,edgecolor=BG,lw=1.5,zorder=3)
a.scatter(d.p[hi],d.l[hi],s=300,color=BLUE,edgecolor=BG,lw=2,zorder=4)
for s,dx,dy,ha in [('New York',0,-82,'center'),('Oklahoma',0,12,'center'),('Texas',14,0,'left'),('Florida',-12,-13,'center'),('Louisiana',-12,0,'right'),('New Jersey',0,12,'center'),('Montana',12,0,'left'),('Idaho',12,0,'left'),('Maryland',12,0,'left')]:
    h=s in hi; a.annotate(s+(f'\n\\${d.p[s]:,.0f} premium, \\${d.l[s]:.0f} losses' if h else ''),(d.p[s],d.l[s]),xytext=(dx,dy),textcoords='offset points',ha=ha,va='center' if dy==0 else('bottom' if dy>0 else 'top'),fontsize=17 if h else 16,color=INK if h else SUB,fontweight='semibold' if h else 'regular',zorder=6,path_effects=[pe.withStroke(linewidth=4,foreground=BG)])
a.plot([d.p['New York']]*2,[d.l['New York']-3,130],color=BLUE,lw=1.5,zorder=2)
a.set_xlim(600,1370);a.set_ylim(72,206);a.set_xticks([700,900,1100,1300]);a.set_yticks([80,120,160,200])
a.xaxis.set_major_formatter(lambda v,_:f'\\${v:,.0f}');a.yaxis.set_major_formatter(lambda v,_:f'\\${v:.0f}')
a.grid(color='#e6e5e0',lw=1);a.set_axisbelow(True);a.tick_params(length=0,labelsize=17,labelcolor=SUB)
[s.set_visible(False) for s in a.spines.values()]
a.set_xlabel('Average car insurance premium',fontsize=18,color=SUB,labelpad=10)
T(f,70,388,'Collision losses per insured driver',25,SUB)
T(f,70,1238,'Each dot is a state or DC. Premiums cover more than collision, so this is not a loss ratio.\nData: NAIC premiums (2011) and collision losses (2010), via FiveThirtyEight.',22,SUB,linespacing=1.4)
f.savefig(ROOT / "screenshots" / "premiums_vs_losses.png");
