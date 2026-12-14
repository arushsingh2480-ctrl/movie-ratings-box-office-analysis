CREATE OR REPLACE VIEW genre_summary AS
SELECT g.genre, COUNT(*) films, COUNT(m.rating) rated, AVG(m.rating) avg_rating,
 COUNT(m.revenue) gross_known, AVG(m.revenue) avg_revenue, MEDIAN(m.revenue) median_revenue
FROM movie_genre g JOIN movie m ON m.id=g.id GROUP BY g.genre;

CREATE OR REPLACE VIEW profit_ranking AS
SELECT id,title,release_year,rating,budget,revenue,profit_proxy,
 ROW_NUMBER() OVER(ORDER BY profit_proxy DESC,id) position
FROM movie WHERE profit_proxy IS NOT NULL;

SELECT * FROM profit_ranking WHERE position <= 10 ORDER BY position;
SELECT * FROM genre_summary ORDER BY avg_rating DESC NULLS LAST;
SELECT release_year,COUNT(*) films,AVG(rating) avg_rating,MEDIAN(revenue) median_revenue
FROM movie WHERE release_year IS NOT NULL GROUP BY release_year ORDER BY release_year;
SELECT COUNT(*) films,COUNT(rating) rated,COUNT(revenue) gross_known,
 COUNT(profit_proxy) profit_eligible FROM movie;
SELECT genre, rated, avg_rating, gross_known, avg_revenue FROM genre_summary
WHERE genre IN ('Western','Documentary','Foreign') ORDER BY genre;
