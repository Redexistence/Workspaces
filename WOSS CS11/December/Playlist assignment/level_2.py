"""
Playlist Generator - Level 2
"""


def display_songs(song_library):
    # this print all songs in available library
    print("Available Songs:")
    for song in song_library:
        print(song)


def main():
    # Preset list of at least 10 songs formatted as: Song Title - Artist Name (Genres)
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


if __name__ == "__main__":
    main()