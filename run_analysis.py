from pathlib import Path
import argparse
import html
import json
import sqlite3
import pandas as pd
import plotly.express as px
from plotnine.data import txhousing, diamonds

ROOT = Path(__file__).resolve().parent

def load(slug):
    if slug == 'real-estate-market-intelligence':
        raw = txhousing.copy()
        return raw, raw.copy()
    if slug == 'retail-diamond-pricing':
        raw = diamonds.copy()
        df = raw.loc[(raw[['x','y','z','carat','price']] > 0).all(axis=1)].copy()
        df['price_per_carat'] = df.price / df.carat
        df['carat_band'] = pd.cut(df.carat, [0,.5,1,1.5,2,float('inf')], labels=['0–0.5','0.5–1','1–1.5','1.5–2','2+']).astype(str)
        return raw, df
    if slug == 'restaurant-spending-analysis':
        raw = px.data.tips()
        df = raw.loc[(raw.total_bill>0)&(raw.tip>=0)&(raw['size']>0),['total_bill','tip','day','time','size']].copy()
        df['spend_per_guest'] = df.total_bill / df['size']
        return raw, df
    if slug == 'car-sharing-utilization':
        raw = px.data.carshare()
        df = raw.dropna().copy()
        df['zone_id'] = ['Z%03d' % (i+1) for i in df.index]
        return raw, df
    if slug == 'global-health-economic-trends':
        raw = px.data.gapminder()
        return raw, raw.dropna(subset=['lifeExp','pop','gdpPercap']).copy()
    if slug == 'historical-stock-performance':
        raw = px.data.stocks()
        df = raw.melt(id_vars='date',var_name='ticker',value_name='price_index').dropna()
        return raw, df
    raise ValueError(slug)

def run(slug):
    folder = ROOT / slug
    out = folder / 'outputs'
    out.mkdir(exist_ok=True)
    config = json.loads((folder / 'project.json').read_text(encoding='utf-8'))
    raw, df = load(slug)
    quality = {'source_rows':len(raw),'analysis_rows':len(df),'missing_by_column':raw.isna().sum().to_dict(),'exact_duplicate_source_rows':int(raw.duplicated().sum())}
    (out/'quality.json').write_text(json.dumps(quality,indent=2,default=int))
    df.to_csv(out/'cleaned.csv',index=False)
    results = {}
    with sqlite3.connect(out/'analysis.sqlite') as conn:
        df.to_sql('fact',conn,if_exists='replace',index=False)
        for name in config['queries']:
            sql = (folder/'sql'/f'{name}.sql').read_text(encoding='utf-8')
            table = pd.read_sql_query(sql,conn)
            assert not table.empty, name
            results[name] = table
            table.to_csv(out/f'{name}.csv',index=False)
    with pd.ExcelWriter(out/'analysis.xlsx',engine='openpyxl') as writer:
        pd.DataFrame({'column':list(quality['missing_by_column']),'missing':list(quality['missing_by_column'].values())}).to_excel(writer,sheet_name='Data quality',index=False)
        for name, table in results.items():
            table.to_excel(writer,sheet_name=name[:31],index=False)
        for sheet in writer.book.worksheets:
            sheet.freeze_panes='A2'
            sheet.auto_filter.ref=sheet.dimensions
            for col in sheet.columns:
                sheet.column_dimensions[col[0].column_letter].width=min(45,max(14,max(len(str(c.value or '')) for c in col)+2))
    charts=[]
    for name, table in results.items():
        x,y=table.columns[:2]
        fig=px.bar(table,x=x,y=y,title=name.replace('_',' ').title(),template='plotly_white')
        charts.append(fig)
    if slug=='car-sharing-utilization':
        charts.append(px.scatter(df,x='centroid_lon',y='centroid_lat',size='car_hours',color='peak_hour',hover_name='zone_id',title='Zone utilization by geographic centroid'))
    elif slug=='historical-stock-performance':
        charts.append(px.line(df,x='date',y='price_index',color='ticker',title='Normalized price history'))
    elif slug=='global-health-economic-trends':
        charts.append(px.scatter(df[df.year==2007],x='gdpPercap',y='lifeExp',log_x=True,color='continent',size='pop',hover_name='country',title='2007 income and life expectancy'))
    blocks=''.join(f'<section>{fig.to_html(full_html=False,include_plotlyjs=(i==0))}</section>' for i,fig in enumerate(charts))
    esc=html.escape
    page=f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(config['title'])}</title><style>body{{background:#eef3f7;color:#15334c;font:16px Arial,sans-serif;margin:0}}main{{max-width:1200px;margin:auto;padding:24px}}header,section{{background:white;border-radius:12px;padding:20px;margin:14px 0}}header{{background:#15334c;color:white}}.kpi{{font-size:24px;font-weight:bold}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:12px}}section{{min-width:0}}</style><main><header><h1>{esc(config['title'])}</h1><p>{esc(config['question'])}</p><p class="kpi">{len(df):,} analysis rows</p></header><div class="grid">{blocks}</div><section><h2>Interpretation</h2><p>{esc(config['finding'])}</p><h2>Limitations</h2><p>{esc(config['limits'])}</p><a href="{esc(config['source'],quote=True)}">Data documentation</a></section></main></html>"""
    (out/'dashboard.html').write_text(page,encoding='utf-8')
    print(slug,quality['source_rows'],quality['analysis_rows'],list(results))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('project',choices=['all']+[p.parent.name for p in ROOT.glob('*/project.json')])
    arg=parser.parse_args().project
    for slug in (sorted(p.parent.name for p in ROOT.glob('*/project.json')) if arg=='all' else [arg]):
        run(slug)
