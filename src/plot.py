"""Optional figures based on the same published snapshots."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from analyze import read, rank
ROOT=Path(__file__).resolve().parents[1]
for file,key,desc,title,xlabel,out in [
 ('low_access_2024.csv','access_pct',False,'Lowest electricity access rates | 2024','Population with access (%)','lowest_access.png'),
 ('high_deficit_2024.csv','deficit_million',True,'Largest electricity access deficits | 2024','People without access (millions)','largest_deficits.png')]:
    rows=rank(read(file),key,desc)[:10][::-1]
    fig,ax=plt.subplots(figsize=(10,5.5))
    bars=ax.barh([r['country'] for r in rows],[float(r[key]) for r in rows],color='#147D88')
    ax.bar_label(bars,fmt='%.1f',padding=4)
    ax.set_xlim(0,100 if key=='access_pct' else 100)
    ax.set(title=title,xlabel=xlabel)
    ax.spines[['top','right']].set_visible(False)
    fig.text(.02,.015,'Source: Tracking SDG 7 (2026), figs. 1.11–1.12. Rounded estimates.',fontsize=8)
    fig.tight_layout(rect=[0,.04,1,1]);fig.savefig(ROOT/'reports'/out,dpi=150);plt.close(fig)
