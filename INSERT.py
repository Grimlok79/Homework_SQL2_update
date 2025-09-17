INSERT
INTO
genre(title)
VALUES('pop'),('folk'), ('rock');


INSERT
INTO
artist(name_artist)
VALUES('ABBA'), ('Кадышева'), ('КиШ'), ('MORGENSHTERN');


INSERT
INTO
genre_artist(genre_id, artist_id)
VALUES(1, 1), (2, 2), (3, 3), (1, 4);


INSERT
INTO
album(title_album, year)
VALUES('Arrival', 1976),
('Greatest Hits Vol. 2', 1979),
('Всё как прежде', 2018),
('Новорожденный снег', 2022),
('Продавец кошмаров', 2006),
('Cadillac', 2020);


INSERT
INTO
artist_album(album_id, artist_id)
VALUES(1, 1), (2, 1), (3, 2), (4, 2), (5, 3), (6, 4);


INSERT
INTO
trek(name_trek, duration, album_id)
VALUES('Money, Money, Money', 183, 1),
('Gimme! Gimme! Gimme!', 268, 2),
('Мой новорожденный снег', 143, 4),
('Белый ветер', 206, 3),
('Отражение', 320, 5),
('My Cadillac', 154, 6);


INSERT
INTO
collection(title, year)
VALUES('Золотые Хиты', 2015), ('SuperPlatinum', 2025), ('Silver albom', 2017), ('Gold Songs', 2020);


INSERT
INTO
trek_collection(trek_id, collection_id)
VALUES(1, 1), (5, 1), (6, 1), (2, 2), (3, 2), (4, 2), (1, 3), (2, 3), (3, 3), (5, 3),
(1, 4), (2, 4);
