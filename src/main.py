import sqlite3

con = sqlite3.connect("music_store.db")
cur = con.cursor()


def menu():
    pass

def add_song(name: str, artist: str, category: str, link: str):
    """Add a new song to the music database.
    
    Args:
        name (str): Name of the song
        artist (str): Name of the artist
        category (str): Genre of the song 
        link (str): URL link to the song
        
    Returns:
        None
        
    Raises:
        sqlite3.Error: If there's an error inserting into the database
    """
    try:
        cur.execute("INSERT INTO music(name, artist, category, link) VALUES(?, ?, ?, ?)", (name, artist, category, link))
        con.commit()
        print(f"Added song: {name} by {artist}")
    except sqlite3.Error as e:
        print(f"Error adding song: {e}")

def add_djset(name: str, artist: str, category: str, link: str):
    """Add a new DJ set to the djsets database.
    
    Args:
        name (str): Name of the DJ set
        artist (str): Name of the DJ/artist
        category (str): Genre/category of the DJ set
        link (str): URL link to the DJ set
        
    Returns:
        None
        
    Raises:
        sqlite3.Error: If there's an error inserting into the database
    """
    try:
        cur.execute("INSERT INTO djsets(name, artist, category, link) VALUES(?, ?, ?, ?)", (name, artist, category, link))
        con.commit()
        print(f"Added DJ set: {name} by {artist}")
    except sqlite3.Error as e:
        print(f"Error adding DJ set: {e}")

def list_songs():
    """List all songs in the database.
    
    Returns:
        None: Prints all songs to console
    """
    #list all the songs in the database
    cur.execute()
    pass

def list_all():
    """List all songs and DJ sets in the database.
    
    Returns:
        None: Prints all records to console
    """
    pass

def main():
    #add_song("Test","Test artist", "test-genre", "https://example.com/test")
    add_djset("Test","Test artist", "test-genre", "https://example.com/test")
    print("Music Store!")

if __name__ == "__main__":
    main()