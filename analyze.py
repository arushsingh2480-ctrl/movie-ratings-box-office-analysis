"""Rebuild the movie fact, genre bridge, evidence tables and human-checkable workbook."""
from pathlib import Path
import json
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parent
DATA, OUT = ROOT / 'data', ROOT / 'outputs'
OUT.mkdir(exist_ok=True)
raw = pd.read_csv(DATA / 'source.csv')
assert raw.id.is_unique and raw.id.notna().all()
released = raw.loc[raw.status.eq('Released')].copy()
# The source combines ratings and finances. Split into logical feeds and validate their join.
finance = released[['id','title','release_date','budget','revenue']].copy()
ratings = released[['id','vote_average','vote_count']].copy()
movies = finance.merge(ratings, on='id', validate='one_to_one')
movies['year'] = pd.to_datetime(movies.release_date, errors='raise').dt.year.astype('Int64')
movies[['budget','revenue']] = movies[['budget','revenue']].where(movies[['budget','revenue']] > 0).astype('Int64')
movies['rating'] = movies.vote_average.where(movies.vote_count.gt(0) & movies.vote_average.between(0,10))
movies['profit_proxy'] = movies.revenue - movies.budget
movies = movies.drop(columns='vote_average')
tags = [(r.id,g['name']) for r in released.itertuples() for g in (json.loads(r.genres) or [{'name':'Unclassified'}])]
bridge = pd.DataFrame(tags, columns=['id','genre']).drop_duplicates()
assert set(bridge.id) == set(movies.id)
expanded = bridge.merge(movies,on='id',validate='many_to_one')
genre = expanded.groupby('genre').agg(films=('id','size'),rated=('rating','count'),avg_rating=('rating','mean'),gross_known=('revenue','count'),avg_revenue=('revenue','mean'),median_revenue=('revenue','median')).reset_index()
top = movies.dropna(subset=['profit_proxy']).sort_values(['profit_proxy','id'],ascending=[False,True]).head(10)
years = movies.groupby('year').agg(films=('id','size'),rated=('rating','count'),avg_rating=('rating','mean'),gross_known=('revenue','count'),median_revenue=('revenue','median')).reset_index()
for name,frame in {'movies':movies,'movie_genre':bridge,'genres':genre,'years':years,'top10':top}.items():
    frame.to_csv(OUT / (name+'.csv'),index=False)
pair = movies.dropna(subset=['rating','revenue']).copy()
def rank_corr(frame,x,y):
    return float(frame[x].rank().corr(frame[y].rank()))
eligible=movies.dropna(subset=['budget','revenue'])
stats={'raw':len(raw),'films':len(movies),'excluded':len(raw)-len(movies),'years':[int(movies.year.min()),int(movies.year.max())],
       'missing_year':int(movies.year.isna().sum()),'missing_budget':int(movies.budget.isna().sum()),'missing_gross':int(movies.revenue.isna().sum()),
       'missing_rating':int(movies.rating.isna().sum()),'multi':int((bridge.groupby('id').size()>1).sum()),'eligible':len(eligible),'pairs':len(pair),
       'mean_rating':float(movies.rating.mean()),'median_gross':float(movies.revenue.median()),'rho':rank_corr(pair,'rating','revenue'),
       'rho_budget':rank_corr(eligible,'budget','revenue'),'unclassified':int((bridge.genre=='Unclassified').sum())}
(OUT/'metrics.json').write_text(json.dumps(stats,indent=2))
# Independent check from original records, using explicit loops instead of the genre bridge.
with pd.ExcelWriter(OUT/'Verification.xlsx',engine='xlsxwriter') as writer:
    rows=[]
    for name in ['Western','Documentary','Foreign']:
        items=[]
        for r in raw.itertuples():
            if r.status=='Released' and name in [g['name'] for g in json.loads(r.genres)]:
                items.append([r.id,r.title,r.vote_average if r.vote_count>0 and 0<=r.vote_average<=10 else None,r.revenue if r.revenue>0 else None])
        detail=pd.DataFrame(items,columns=['ID','Title','Rating','Gross USD'])
        detail.to_excel(writer,sheet_name=name,index=False)
        ws=writer.sheets[name];ws.freeze_panes(1,2);ws.set_column('A:A',12);ws.set_column('B:B',50);ws.set_column('C:D',20)
        target=genre.set_index('genre').loc[name]
        for col,field,letter in [('Rating','avg_rating','C'),('Gross USD','avg_revenue','D')]:
            values=detail[col].dropna().tolist();avg=sum(values)/len(values)
            assert np.isclose(target[field],avg,rtol=1e-12)
            rows.append([name,col,len(values),sum(values),avg,target[field],len(detail),letter])
    summary=pd.DataFrame(rows,columns=['Genre','Metric','Known count','Sum','Manual average','Python average','Film rows','Column'])
    summary.iloc[:,:6].to_excel(writer,sheet_name='Checks',index=False)
    ws=writer.sheets['Checks'];ws.activate();ws.set_column('A:G',20);ws.write('G1','Difference')
    for i,(g,col,n,total,avg,expected,nrows,letter) in enumerate(rows,1):
        ref=f"'{g}'!{letter}2:{letter}{nrows+1}";r=i+1
        for j,formula,value in [(2,f'=COUNT({ref})',n),(3,f'=SUM({ref})',total),(4,f'=D{r}/C{r}',avg),(6,f'=E{r}-F{r}',avg-expected)]:
            ws.write_formula(i,j,formula,None,value)
    summary.iloc[:,:6].to_csv(OUT/'manual_checks.csv',index=False)
print(json.dumps(stats,indent=2));print(top[['title','profit_proxy']].to_string(index=False))
