CREATE TABLE IF NOT EXISTS music(
    id INTEGER PRIMARY KEY,
    name VARCHAR(255),
    artist VARCHAR(255) NOT NULL,
    category VARCHAR(100),
    link VARCHAR(255)UNIQUE,
    UNIQUE(name, artist)
);

CREATE TABLE IF NOT EXISTS djsets(
    id INTEGER PRIMARY KEY,
    name VARCHAR(255),
    artist VARCHAR(255) NOT NULL,
    category VARCHAR(100),
    link VARCHAR(255)UNIQUE,
    UNIQUE(name, artist)
);

INSERT INTO music(name, artist, category,link) VALUES('Test', 'Test', 'Test-Genere','https://example.com');
INSERT INTO djsets(name, artist, category,link) VALUES('Test', 'Test', 'Test-Genere','https://example.com')