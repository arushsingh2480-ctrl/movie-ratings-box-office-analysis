# Movie Ratings and Box-Office Analysis
Arush Pratap Singh • ABES Engineering College • B.Tech CSE • Project 22

## Start here
Download and extract **Movie_Ratings_Box_Office_Project.zip** for the full source tree, input data, generated outputs and build scripts. Run the reproduction commands from its Movie_Project folder.

- Double-click **Dashboard.html** in Chrome, Safari, Edge or Firefox. Data and logic are embedded. No server, account or API key is required.
- For the classroom, open **Presentation.pptx**, then demonstrate a genre filter and a decade drill-down. **Dashboard_Demo.mp4** is a 30-second captioned walkthrough.
- **Project_Report.pdf** contains the research question, data model, quality report, three manual checks, findings and sources. **Viva.md** is a short Hinglish presentation guide.

## Research question and findings
How strongly do ratings track worldwide theatrical gross in this historical sample? Which genres earn more on average? Which films have the largest difference between gross and production budget?

4,795 released films were retained from 4,803 source records. The 3,373 rating/revenue pairs give Spearman rho 0.114. Budget/revenue rho is 0.678 on 3,228 pairs. The two statistics have different denominators. Avatar leads on gross minus production budget at $2,550,965,087. All dollar figures are nominal USD. Box office includes the exhibitor share and omits ancillary revenue. Marketing, distribution and financing costs are unavailable.

## Reproduce in Python
From the extracted Movie_Project folder, use Python 3.11 or later. On a Mac:
```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 analyze.py
python3 build_dashboard.py
python3 build_sql.py
python3 build_powerbi.py
python3 verify.py
```
On Windows activate the environment with `.venv\Scripts\activate`. Source rows are bundled. Rebuilding requires no dataset download. The PDF and slides are already generated. Optional report regeneration uses matplotlib and playwright plus a browser installed with `python -m playwright install chromium`; then run `python src/report.py`. A Chromium executable can also be supplied through CHROME_BIN.

## Tables and counting rules
| Output | Grain | Measures |
|---|---|---|
| data/source.csv | One source record per TMDB ID | Nine original fields including status and genre JSON |
| outputs/movies.csv | One released movie per unique ID | Date/year, budget, gross, rating, vote count, gross minus budget |
| outputs/movie_genre.csv | One unique ID–genre pair | Membership bridge |
| outputs/genres.csv | One genre | Film, rated and known-gross counts; mean rating, mean/median gross |
| outputs/years.csv | One known release year | Counts, mean rating and median gross |
| outputs/top10.csv | One ranked movie | Descending gross minus budget, ID for ties |
| outputs/metrics.json | Whole sample | Coverage, missingness, correlations and summary KPIs |

The source supplies both ratings and finances in the same record. The Python script creates two logical extracts, checks a one-to-one ID merge, then explodes genre memberships. One vote per rated movie is used for the mean rating, independently of vote count. No-vote films have unknown audience scores. Each tagged genre receives one whole-movie observation. Overall measures come directly from the movie table. Never sum genre totals to recover an overall total. Empty genre lists are labeled Unclassified. Positive reported financial figures are retained as supplied, including unusually small values. The sample and dollar values are historical.

## Verification and assignment acceptance
Open **outputs/Verification.xlsx** and start on **Checks**. COUNT and SUM reference the underlying film cells on the Western, Documentary and Foreign sheets. Manual average is sum / eligible count. Column G compares each manual result with Python; any tiny floating-point residual rounds to zero. The building script independently scans the source rows for these checks.

| Acceptance item | Evidence |
|---|---|
| Genre rating and revenue | outputs/genres.csv, Verification.xlsx, Oracle genre_summary view |
| Missing budget and zero revenue | 1,032 unknown budgets, 1,420 unknown grosses; clean money fields use nulls |
| Multi-genre coverage | 3,870 multi-genre movies; 12,172 unique memberships; one fact per film |
| Top ten by profit proxy | Report page 5, dashboard ranking and Oracle profit_ranking |
| Genre and year drill-down | Interactive dashboard, and editable Power BI project |
| Reconciliation | verify.py loads the Oracle inserts into SQLite with date/type compatibility adjustments and checks every genre metric and the ten ranked IDs and amounts |

## Oracle
From the oracle/ folder of a fresh UTF-8 schema, open SQLcl or SQL*Plus and run `@run.sql`. The script creates the tables, inserts the supplied cleaned data, commits, builds two views and selects the results. The loader is designed for a fresh schema; its primary keys reject duplicate loads. Expected counts: 4,795 films, 4,734 rated, 3,375 reported grosses, 3,228 eligible financial pairs. The Oracle FreeSQL run confirmed 4,795 films, 12,172 genre memberships, Avatar in first place, and summary results for Documentary, Foreign and Western. SQLite reconciliation exercises the exported inserts and analysis logic.

## Power BI
The powerbi/ folder contains Cinema.pbip, Cinema.Report and Cinema.SemanticModel. Keep those three together and open Cinema.pbip in a current Windows Power BI Desktop with project support. Refresh the embedded import model. It contains the movie, genre-membership and overall top-ten tables; no external path is needed. The first page offers genre and year slicers, film count, mean rating, genre gross and a decade/year trend. Use the chart’s drill control on a decade. The second page is the fixed overall top ten. To produce a binary submission, use Desktop’s Save As and select PBIX. The project JSON and embedded table payloads were checked. Desktop rendering, refresh and PBIX export still need verification in Windows.

## Data provenance
- Dataset description: https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata
- Original CSV mirror used: https://raw.githubusercontent.com/missvicki/TMDb-movie-data/master/tmdb_5000_movies.csv
- Source CSV SHA-256: 1e0584a8dd374120e4ed4f2b81f0d2bd0eb95a554708e4a350d00ed5c46d2825
- Included source extract SHA-256: 536c1e723978a7262d839486fe18a4ed9f3d264f5331ced753f950710273472e
- TMDB supplies the data. This project is independent of TMDB. Scores and grosses can differ from current listings.
- Power BI project specification: https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-report

## Repository
A portable Git repository is supplied as **Movie_Project.bundle** beside this folder. To obtain the repository with its project commit, run `git clone Movie_Project.bundle movie-analysis` from the directory containing the bundle. No GitHub remote is configured.
