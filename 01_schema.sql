-- Run once in a fresh user schema. Import with SQL*Plus or SQLcl in UTF-8.
CREATE TABLE movie (
 id NUMBER(10) PRIMARY KEY, title VARCHAR2(500 CHAR) NOT NULL,
 release_date DATE, release_year NUMBER(4), budget NUMBER(16) CHECK (budget>0),
 revenue NUMBER(16) CHECK (revenue>0), rating NUMBER(4,2) CHECK (rating BETWEEN 0 AND 10),
 vote_count NUMBER(10) NOT NULL,
 profit_proxy NUMBER GENERATED ALWAYS AS (revenue-budget) VIRTUAL
);
CREATE TABLE movie_genre (
 id NUMBER(10) REFERENCES movie(id), genre VARCHAR2(80 CHAR),
 CONSTRAINT movie_genre_pk PRIMARY KEY(id,genre)
);
