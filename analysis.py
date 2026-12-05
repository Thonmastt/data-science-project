"""Portfolio extension of the CISC7204 laptop-pricing exercises.

New analysis prepared with AI assistance; no causal or population claims.
Run fetch_data.py first. CSV is obtained from IBM Skills Network, not bundled.
"""
from pathlib import Path
import json
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parent

def main():
    df = pd.read_csv(ROOT/'data/laptops.csv')
    needed = ['RAM_GB','Price','CPU_frequency']
    if df[needed].isna().any().any():
        raise ValueError('Missing values in analysis fields; review preprocessing.')
    if (df.Price <= 0).any():
        raise ValueError('Nonpositive price.')
    images = ROOT/'images'; images.mkdir(exist_ok=True)
    results = ROOT/'results'; results.mkdir(exist_ok=True)
    summary = df.groupby('RAM_GB').Price.agg(['count','median','mean']).round(2)
    summary.to_csv(results/'price_by_ram.csv')
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False})
    fig, ax = plt.subplots(figsize=(9,5.5))
    groups = sorted(df.RAM_GB.unique())
    ax.boxplot([df.loc[df.RAM_GB==g,'Price'] for g in groups],tick_labels=[f'{g:g} GB\nn={int(summary.loc[g,"count"])}' for g in groups],patch_artist=True,boxprops={'facecolor':'#b7d5e7'})
    ax.set(xlabel='Installed RAM',ylabel='Laptop price (course dataset units)',title='Laptop prices vary across RAM groups')
    fig.text(.12,.015,'Source: IBM Skills Network laptop pricing dataset, processed Module 02 version.',fontsize=9)
    fig.tight_layout(rect=[0,.04,1,1]);fig.savefig(images/'price_by_ram.png',dpi=180);plt.close(fig)
    fig, ax = plt.subplots(figsize=(9,5.5))
    points=ax.scatter(df.CPU_frequency,df.Price,c=df.RAM_GB,cmap='viridis',alpha=.65,s=35,edgecolors='none')
    fig.colorbar(points,ax=ax,label='RAM (GB)')
    ax.set(xlabel='CPU frequency / maximum CPU frequency (unitless)',ylabel='Laptop price (course dataset units)',title='CPU frequency alone does not explain laptop prices')
    fig.text(.12,.015,'Source: IBM Skills Network. CPU frequency is normalized in the supplied file.',fontsize=9)
    fig.tight_layout(rect=[0,.04,1,1]);fig.savefig(images/'cpu_vs_price.png',dpi=180);plt.close(fig)
    stats={'rows':len(df),'columns':len(df.columns),'median_price':float(df.Price.median()),'cpu_price_pearson_r':float(df.CPU_frequency.corr(df.Price)),'ram_price_pearson_r':float(df.RAM_GB.corr(df.Price)),'ram_groups':summary.reset_index().to_dict(orient='records')}
    (results/'summary.json').write_text(json.dumps(stats,indent=2)+'\n')
    print(json.dumps(stats,indent=2))

if __name__=='__main__': main()
