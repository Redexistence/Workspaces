"""
Playlist Generator - Level 4-
"""

import os
import pygame


def load_font(size, bold=False):
    # Font load
    font = pygame.font.Font(None, size)
    if bold:
        font.set_bold(True)
    return font


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LIBRARY_FILE = os.path.join(SCRIPT_DIR, "song.txt")


def load_songs_from_file(filename):
    # Read songs from txt
    if not os.path.exists(filename):
        print(f"Error: '{filename}' not found.")
        return []
    with open(filename, "r", encoding="utf-8") as file:
        return [line.strip() for line in file if line.strip()]


def get_songs_by_genre(song_library, target_genre):
    # by genre
    matched = []
    for song in song_library:
        if "(" in song and ")" in song:
            genres_part = song.split("(", 1)[1].split(")", 1)[0]
            genres_list = [g.strip().lower() for g in genres_part.split(",")]
            if target_genre.lower() in genres_list:
                matched.append(song)
    return matched


def get_songs_by_artist(song_library, target_artist):
    # by singer
    matched = []
    for song in song_library:
        if " - " in song and "(" in song:
            artist_part = song.split(" - ", 1)[1].split("(", 1)[0].strip()
            if artist_part.lower() == target_artist.lower():
                matched.append(song)
    return matched


def display_graphical_playlist(title, playlist, fallback_message=""):
    # Playlist or error not found
    pygame.init()
    width, height = 860, 640
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Playlist Generator - Level 4-")

    bg_color = (24, 28, 36)
    header_color = (100, 210, 255)
    text_color = (240, 240, 240)
    warn_color = (255, 120, 120)
    card_color = (38, 44, 58)

    title_font = load_font(32, bold=True)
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

        y_offset = 95
        if not playlist:
            msg_surf = song_font.render(fallback_message, True, warn_color)
            screen.blit(msg_surf, (40, y_offset))
        else:
            for idx, song in enumerate(playlist, start=1):
                pygame.draw.rect(screen, card_color, (40, y_offset - 5, width - 80, 36), border_radius=6)
                song_surf = song_font.render(f"{idx}. {song}", True, text_color)
                screen.blit(song_surf, (55, y_offset))
                y_offset += 45

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()


def main():
    songs = load_songs_from_file(LIBRARY_FILE)
    if not songs:
        return

    print("Available Library Songs: ")
    for s in songs:
        print(s)

    choice = input("\nFilter by 'Genre' or 'Artist'? ").strip().lower()

    if choice == "artist":
        artist = input("Enter the artist name: ").strip()
        playlist = get_songs_by_artist(songs, artist)
        if not playlist:
            msg = f"Artist '{artist}' not found in the library. Please try a different artist."
            print(msg)
            display_graphical_playlist("Artist Search Result", [], msg)
        else:
            for s in playlist:
                print(s)
            display_graphical_playlist(f"Playlist - Artist: {artist.title()}", playlist)
    else:
        genre = input("Enter the genre: ").strip()
        playlist = get_songs_by_genre(songs, genre)
        if not playlist:
            msg = f"No songs match '{genre}'. Please try different genres."
            print(msg)
            display_graphical_playlist("Genre Search Result", [], msg)
        else:
            for s in playlist:
                print(s)
            display_graphical_playlist(f"Playlist - Genre: {genre.title()}", playlist)


if __name__ == "__main__":
    main()