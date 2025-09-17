SELECT name_trek, duration
FROM trek
WHERE duration = (SELECT MAX(duration) FROM trek);


SELECT name_trek
FROM trek
WHERE duration >= 210;


SELECT title
FROM collection
WHERE year BETWEEN 2018 AND 2020;


SELECT name_artist
FROM artist
WHERE name_artist NOT LIKE '%.%'
AND name_artist NOT LIKE '% %'
AND name_artist NOT LIKE '%-%'
AND name_artist NOT LIKE '%/_%';


SELECT name_trek
FROM trek
WHERE name_trek ~ '\y[Мм]ой\y'
   OR name_trek ~* '\ymy\y';


SELECT g.title, COUNT(ga.artist_id)
FROM genre g
JOIN genre_artist ga ON g.genre_id = ga.genre_id
GROUP BY g.title;


SELECT COUNT(t.trek_id) AS cnt_trek
FROM trek t
JOIN album a ON t.album_id = a.album_id
WHERE a.year BETWEEN 2019 AND 2020;


SELECT a.title_album, AVG(t.duration)
FROM trek t
JOIN album a ON t.album_id = a.album_id
GROUP BY a.title_album;


SELECT name_artist
FROM artist
WHERE name_artist NOT IN (
    SELECT ar.name_artist
    FROM artist ar
    JOIN artist_album aa ON ar.artist_id = aa.artist_id
    JOIN album al ON aa.album_id = al.album_id
    WHERE al.year = 2020);


SELECT DISTINCT c.title
FROM collection c
JOIN trek_collection tc ON c.id = tc.collection_id
JOIN trek t ON tc.trek_id = t.trek_id
JOIN artist_album aa ON t.album_id = aa.album_id
JOIN artist a ON aa.artist_id = a.artist_id
WHERE a.name_artist = 'Кадышева';