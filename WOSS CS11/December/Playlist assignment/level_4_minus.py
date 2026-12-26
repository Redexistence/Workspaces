# Playlist Generator - Level 4-
# Loads the songs from song.txt, filters them by genre or artist,
# and shows the result (or a "not found" message) in a Pygame window.

import os
import pygame

# Build the path to song.txt from the folder this .py file is in,
# so it still works if the program is started from a different folder.
SCRIPT_FOLDER = os.path.dirname(os.path.abspath(__file__))
LIBRARY_FILE = os.path.join(SCRIPT_FOLDER, "song.txt")


# Reads song.txt and returns a list with one song per line.
# Empty lines are skipped.
def load_songs(filename):
    if not os.path.exists(filename):
        print(f"Error: '{filename}' not found.")
        return []

    songs = []
    # "with" closes the file automatically when we are done with it
    with open(filename, "r", encoding="utf-8") as file:
        # Read the file one line at a time
        for line in file:
            line = line.strip()  # remove spaces and the newline at the end
            if line != "":
                songs.append(line)
    return songs


# Returns the genres of one song as a lowercase list.
# Example: "Starboy - The Weeknd (Pop, R&B)" gives ["pop", "r&b"]
def get_genres(song):
    if "(" not in song:
        return []
    inside = song.split("(")[1].replace(")", "")
    genres = []
    for genre in inside.split(","):
        genres.append(genre.strip().lower())
    return genres


# Returns the artist of one song in lowercase.
# Example: "Starboy - The Weeknd (Pop, R&B)" gives "the weeknd"
def get_artist(song):
    if " - " not in song:
        return ""
    after_dash = song.split(" - ")[1]
    return after_dash.split("(")[0].strip().lower()


# Returns only the songs that have the chosen genre.
def get_songs_by_genre(song_library, genre):
    matches = []
    for song in song_library:
        if genre.lower() in get_genres(song):
            matches.append(song)
    return matches


# Returns only the songs by the chosen artist.
def get_songs_by_artist(song_library, artist):
    matches = []
    for song in song_library:
        if get_artist(song) == artist.lower():
            matches.append(song)
    return matches


# Opens a Pygame window with a title and the playlist.
# If the playlist is empty, it shows the message in red instead.
def display_playlist(title, playlist, message=""):
    pygame.init()
    screen = pygame.display.set_mode((860, 640))
    pygame.display.set_caption("Playlist Generator - Level 4-")

    title_font = pygame.font.Font(None, 32)
    song_font = pygame.font.Font(None, 24)
    clock = pygame.time.Clock()

    running = True
    # Main loop: keeps redrawing the window until the user closes it
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((24, 28, 36))
        screen.blit(title_font.render(title, True, (100, 210, 255)), (40, 30))

        y = 95
        if len(playlist) == 0:
            screen.blit(song_font.render(message, True, (255, 120, 120)), (40, y))

        # Draw each song in a box, 45 pixels below the one before it
        for number, song in enumerate(playlist, 1):
            pygame.draw.rect(screen, (38, 44, 58), (40, y - 5, 780, 36))
            text = song_font.render(f"{number}. {song}", True, (240, 240, 240))
            screen.blit(text, (55, y))
            y += 45

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()


def main():
    songs = load_songs(LIBRARY_FILE)
    # Stop the program if the file was missing or empty
    if len(songs) == 0:
        return

    print("Available Library Songs:")
    for song in songs:
        print(song)

    choice = input("\nFilter by 'Genre' or 'Artist'? ").strip().lower()

    if choice == "artist":
        artist = input("Enter the artist name: ").strip()
        playlist = get_songs_by_artist(songs, artist)
        title = f"Playlist - Artist: {artist.title()}"
        not_found = f"Artist '{artist}' is not in the library. Please try a different artist."
    else:
        genre = input("Enter the genre: ").strip()
        playlist = get_songs_by_genre(songs, genre)
        title = f"Playlist - Genre: {genre.title()}"
        not_found = f"No songs match '{genre}'. Please try a different genre."

    if len(playlist) == 0:
        print(not_found)
        display_playlist("Search Result", [], not_found)
    else:
        for song in playlist:
            print(song)
        display_playlist(title, playlist)


if __name__ == "__main__":
    main()
