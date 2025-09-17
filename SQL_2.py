CREATE TABLE IF NOT EXISTS genre(
    genre_id SERIAL PRIMARY KEY,
    title VARCHAR(40) NOT NULL);

CREATE TABLE IF NOT EXISTS artist(
    artist_id SERIAL PRIMARY KEY,
    name_artist VARCHAR(40) NOT NULL);

CREATE TABLE IF NOT EXISTS genre_artist(
    id SERIAL PRIMARY KEY,
    genre_id INTEGER REFERENCES genre(genre_id),
    artist_id INTEGER REFERENCES artist(artist_id));

CREATE TABLE IF NOT EXISTS album(
    album_id SERIAL PRIMARY KEY,
    title_album VARCHAR(40) NOT NULL,
    year INTEGER CHECK (year > 1900));

CREATE TABLE IF NOT EXISTS artist_album(
    id SERIAL PRIMARY KEY,
    artist_id INTEGER REFERENCES artist(artist_id),
    album_id INTEGER REFERENCES album(album_id));

CREATE TABLE IF NOT EXISTS trek(
    trek_id SERIAL PRIMARY KEY,
    name_trek VARCHAR(40) NOT NULL,
    duration INTEGER CHECK (duration > 0),
    album_id INTEGER REFERENCES album(album_id));

CREATE TABLE IF NOT EXISTS collection(
    id SERIAL PRIMARY KEY,
    title VARCHAR(40) NOT NULL,
    year INTEGER CHECK (year > 1900));

CREATE TABLE IF NOT EXISTS trek_collection(
    id SERIAL PRIMARY KEY,
    trek_id INTEGER REFERENCES trek(trek_id),
    collection_id INTEGER REFERENCES collection(id));