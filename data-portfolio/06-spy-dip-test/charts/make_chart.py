"""Draw the SPY dip chart from data/dip_events.csv. Needs: pandas, matplotlib."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
mpl.rcParams["font.family"] = ["Inter", "DejaVu Sans"]  # Inter if installed
BG='#fcfcfb';INK='#0b0b0b';SUB='#52514e';BLUE='#2a78d6';GR='#b9b8b2'
x = pd.read_csv(ROOT / "data" / "dip_events.csv")["return_next_5d_pct"].sort_values().values
f=plt.figure(figsize=(16,9),dpi=100,facecolor=BG)
def U(x,y,s,z,c=INK,w='regular',**k): f.text(x/1600,1-y/900,s,fontsize=z*.72,color=c,fontweight=w,va='top',**k)
U(70,48,'TESTED, NOT GUESSED  |  #1',26,BLUE,'semibold')
U(70,90,'Does buying the dip in SPY work?',58,w='bold')
U(70,176,'After a 2%+ down day, SPY was higher 5 trading days later 61% of the time. For any day: 58%.',29,SUB)
a=f.add_axes([.085,.145,.875,.575],facecolor=BG)
a.bar(range(len(x)),x,width=.8,color=[BLUE if v>0 else '#e34948' for v in x],zorder=3)
a.axhline(0,color=SUB,lw=1.2,zorder=4);a.grid(axis='y',color='#e6e5e0',lw=1);a.set_xticks([]);a.set_xlim(-.7,len(x)-.3);a.set_ylim(-10.5,9)
a.set_yticks([-8,-4,0,4,8]);a.yaxis.set_major_formatter(lambda v,_:f'{v:+.0f}%' if v else '0%');a.tick_params(length=0,labelsize=17,labelcolor=SUB)
[z.set_visible(False) for z in a.spines.values()]
k=(x<=0).sum()
a.text(k/2-.5,.7,f'{k} times lower',ha='center',fontsize=20,fontweight='semibold',color=INK);a.text((k+len(x))/2-.5,-1.5,f'{len(x)-k} times higher',ha='center',fontsize=20,fontweight='semibold',color=INK)
a.text(1.75,x[0]+.1,f'Worst: {x[0]:.1f}%',fontsize=17,color=SUB);a.text(len(x)-1.9,x[-1]+.1,f'Best: +{x[-1]:.1f}%',fontsize=17,color=SUB,ha='right')
U(70,222,'SPY return over the next 5 trading days, one bar per drop, sorted',23,SUB)
U(70,798,'38 drops of 2% or more, close to close, March 2022 to December 2026. Some windows overlap. Small sample; past results, not a forecast.\nData: Webull daily bars, adjusted.',21,SUB,linespacing=1.4)
f.savefig(ROOT / "screenshots" / "spy_dip_test.png")

