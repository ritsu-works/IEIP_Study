CREATE TABLE student (id INTEGER PRIMARY KEY, dept TEXT);

WITH RECURSIVE ids(n) AS (
    SELECT 1
    UNION ALL
    SELECT n + 1 FROM ids WHERE n < 200
)
INSERT INTO student (id, dept)
SELECT n, CASE
    WHEN n <= 50  THEN 'コンピュータ学科'
    WHEN n <= 150 THEN '電算科'
    ELSE '電気科'
END
FROM ids;
