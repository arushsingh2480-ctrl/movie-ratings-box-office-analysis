"""Check the supplied SQL inserts and aggregations against the published Python results.
SQLite runs the portable subset, with an adapter for Oracle date literals and MEDIAN.
"""
import sqlite3, statistics, json, re
from pathlib import Path
import pandas as pd
root=Path(__file__).resolve().parent
conn=sqlite3.connect(':memory:')
conn.execute('PRAGMA foreign_keys=ON')
class Median:
    def __init__(self): self.values=[]
    def step(self,v):
        if v is not None: self.values.append(v)
    def finalize(self):
        return statistics.median(self.values) if self.values else None
conn.create_aggregate('MEDIAN',1,Median)
ddl=(root/'oracle/01_schema.sql').read_text()
ddl=re.sub(r'VARCHAR2\(\d+ CHAR\)','TEXT',ddl)
conn.executescript(ddl)
load=(root/'oracle/02_load.sql').read_text()
load=re.sub(r",DATE '(\d{4}-\d{2}-\d{2})',",r",'\1',",load)
conn.executescript('BEGIN;\n'+load)
queries=(root/'oracle/03_analysis.sql').read_text().replace('CREATE OR REPLACE VIEW','CREATE VIEW')
conn.executescript(queries)
actual=pd.read_sql_query('SELECT * FROM genre_summary ORDER BY genre',conn)
expected=pd.read_csv(root/'outputs/genres.csv')
pd.testing.assert_frame_equal(actual,expected,check_dtype=False,rtol=1e-10)
rank=pd.read_sql_query('SELECT id, profit_proxy FROM profit_ranking WHERE position<=10 ORDER BY position',conn)
pd.testing.assert_frame_equal(rank,pd.read_csv(root/'outputs/top10.csv')[['id','profit_proxy']],check_dtype=False)
assert conn.execute('SELECT COUNT(*) FROM movie').fetchone()[0]==4795
assert conn.execute('SELECT COUNT(*) FROM movie WHERE budget=0 OR revenue=0').fetchone()[0]==0
assert conn.execute('SELECT COUNT(*) FROM movie WHERE profit_proxy IS NOT NULL').fetchone()[0]==3228
assert conn.execute('SELECT COUNT(*) FROM movie_genre WHERE id=19995').fetchone()[0]>1
assert conn.execute('SELECT COUNT(*) FROM movie WHERE id=19995').fetchone()[0]==1
print('PASS: row counts, genre memberships, missing money rules, all genre metrics and all ten ranked IDs and amounts.')
