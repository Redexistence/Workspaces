# Playlist Generator - Level 2
# Shows a preset library of songs in the console.


# Prints every song in the library, one per line.
def display_songs(song_library):
    print("Available Songs:")
    # Go through the list one song at a time and print it
    for song in song_library:
        print(song)


def main():
    # The preset library. Every song uses the format:
    # Song Title - Artist Name (Genres)
    songs = [
        "Blinding Lights - The Weeknd (Pop, Synth-pop)",
        "Levitating - Dua Lipa (Pop, Disco)",
        "Shape of You - Ed Sheeran (Pop, Dance)",
        "Bohemian Rhapsody - Queen (Rock, Classic Rock)",
        "Hotel California - Eagles (Rock, Classic Rock)",
        "Smells Like Teen Spirit - Nirvana (Rock, Grunge)",
        "Billie Jean - Michael Jackson (Pop, Funk)",
        "Rolling in the Deep - Adele (Pop, Soul)",
        "Someone Like You - Adele (Pop, Soul)",
        "Bad Guy - Billie Eilish (Pop, Electropop)",
        "Starboy - The Weeknd (Pop, R&B)",
        "Humble - Kendrick Lamar (Hip-Hop, Rap)",
    ]

    display_songs(songs)


# This is only True when the file is run directly (python level_2.py),
# not when another file imports it. It is the normal way to start a program.
if __name__ == "__main__":
    main()
