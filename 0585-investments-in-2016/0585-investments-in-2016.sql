WITH tiv_count AS (
    SELECT
        tiv_2015,
        COUNT(*) AS cnt
    FROM Insurance
    GROUP BY tiv_2015
),
location_count AS (
    SELECT
        lat,
        lon,
        COUNT(*) AS cnt
    FROM Insurance
    GROUP BY lat, lon
)

SELECT
    ROUND(SUM(i.tiv_2016), 2) AS tiv_2016
FROM Insurance i
JOIN tiv_count t
    ON i.tiv_2015 = t.tiv_2015
JOIN location_count l
    ON i.lat = l.lat
   AND i.lon = l.lon
WHERE t.cnt > 1
  AND l.cnt = 1;





-- #method-2
-- SELECt ROUND(SUM(tiv_2016),2) AS tiv_2016
-- FROM Insurance 
-- WHERE tiv_2015 IN (             #Find duplicated tiv_2015
--     SELECT tiv_2015
--     FROM Insurance
--     GROUP BY tiv_2015
--     HAVING COUNT(*) > 1
--     )
-- AND (lat,lon) IN (               #Find unique locations
--     SELECT lat,lon
--     FROM Insurance
--     GROUP BY lat,lon
--     HAVING COUNT(*) = 1
-- )             

