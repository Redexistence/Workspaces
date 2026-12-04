"""
Playlist Generator - Level 3+
"""

import pygame


def load_font(size, bold=False):
    # Font safely load
    font = pygame.font.Font(None, size)
    if bold:
        font.set_bold(True)
    return font



def get_songs_by_genre(song_library, target_genre):
    # genre matching songs
    matched = []
    for song in song_library:
        if "(" in song and ")" in song:
            genres_part = song.split("(", 1)[1].split(")", 1)[0]
            genres_list = [g.strip().lower() for g in genres_part.split(",")]
            if target_genre.lower() in genres_list:
                matched.append(song)
    return matched


def get_songs_by_artist(song_library, target_artist):
    # singer matching songs
    matched = []
    for song in song_library:
        if " - " in song and "(" in song:
            artist_part = song.split(" - ", 1)[1].split("(", 1)[0].strip()
            if artist_part.lower() == target_artist.lower():
                matched.append(song)
    return matched


def display_graphical_playlist(title, playlist):
    # pygame display window
    pygame.init()
    width, height = 820, 620
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Playlist Generator - Level 3+")

    bg_color = (24, 28, 36)
    header_color = (100, 210, 255)
    text_color = (240, 240, 240)
    card_color = (38, 44, 58)

    title_font = load_font(34, bold=True)
    song_font = load_font(24)

    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill(bg_color)
        header_surf = title_font.render(title, True, header_color)
        screen.blit(header_surf, (40, 30))

        y_offset = 90
        for idx, song in enumerate(playlist, start=1):
            pygame.draw.rect(screen, card_color, (40, y_offset - 5, width - 80, 36), border_radius=6)
            song_surf = song_font.render(f"{idx}. {song}", True, text_color)
            screen.blit(song_surf, (55, y_offset))
            y_offset += 45

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()


def main():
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

    genres = ["Pop", "Rock", "Hip-Hop", "Soul", "Synth-pop"]

    print("Available Songs: ")
    for s in songs:
        print(s)

    mode = input("\nSearch by 'Genre' or 'Singer'? ").strip().lower()

    if mode == "genre":
        print("The available genres to choose from are:", ", ".join(genres))
        chosen_genre = input("Enter the genre: ").strip()
        playlist = get_songs_by_genre(songs, chosen_genre)
        for s in playlist:
            print(s)
        display_graphical_playlist(f"Playlist - Genre: {chosen_genre.title()}", playlist)
    else:
        while True:
            chosen_singer = input("Enter the singer: ").strip()
            playlist = get_songs_by_artist(songs, chosen_singer)
            if playlist:
                break
            print("The singer is not found or the name is incorrect!")

        for s in playlist:
            print(s)
        display_graphical_playlist(f"Playlist - Artist: {chosen_singer.title()}", playlist)


if __name__ == "__main__":
    main()