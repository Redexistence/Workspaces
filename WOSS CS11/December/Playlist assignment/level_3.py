# Playlist Generator - Level 3
# Asks the user for a genre, then shows the matching songs in a Pygame window.

import pygame


# Returns the genres of one song as a lowercase list.
# Example: "Starboy - The Weeknd (Pop, R&B)" gives ["pop", "r&b"]
def get_genres(song):
    if "(" not in song:
        return []
    # Take the text after "(" and remove the ")" at the end -> "Pop, R&B"
    inside = song.split("(")[1].replace(")", "")
    genres = []
    # Split "Pop, R&B" at the commas and clean up each piece
    for genre in inside.split(","):
        genres.append(genre.strip().lower())
    return genres


# Returns a new list with only the songs that have the chosen genre.
def get_songs_by_genre(song_library, genre):
    matches = []
    # Check every song; keep it if the genre is one of its genres
    for song in song_library:
        if genre.lower() in get_genres(song):
            matches.append(song)
    return matches


# Opens a Pygame window that shows a title and a numbered list of songs.
# The window stays open until the user closes it.
def display_playlist(title, playlist):
    pygame.init()
    screen = pygame.display.set_mode((820, 620))
    pygame.display.set_caption("Playlist Generator - Level 3")

    # pygame.font.Font(None, size) uses Pygame's built-in default font
    title_font = pygame.font.Font(None, 34)
    song_font = pygame.font.Font(None, 24)
    clock = pygame.time.Clock()

    running = True
    # Main loop: runs about 30 times per second until the window is closed
    while running:
        # Check everything the user did since the last frame
        for event in pygame.event.get():
            # The X button on the window was clicked
            if event.type == pygame.QUIT:
                running = False

        # Clear the screen with a dark background colour (red, green, blue)
        screen.fill((24, 28, 36))

        # render() turns text into an image, blit() draws that image at (x, y)
        title_image = title_font.render(title, True, (100, 210, 255))
        screen.blit(title_image, (40, 30))

        y = 90
        if len(playlist) == 0:
            message = song_font.render("No songs found for this genre.", True, (240, 240, 240))
            screen.blit(message, (40, y))

        # Draw each song on its own box, moving down 45 pixels every time.
        # enumerate(..., 1) gives a number starting at 1 together with each song.
        for number, song in enumerate(playlist, 1):
            pygame.draw.rect(screen, (38, 44, 58), (40, y - 5, 740, 36))
            text = song_font.render(f"{number}. {song}", True, (240, 240, 240))
            screen.blit(text, (55, y))
            y += 45

        # Show what we just drew, then wait so the loop runs at 30 frames per second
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

    # Print the whole library in the console first
    print("Available Songs:")
    for song in songs:
        print(song)

    # ", ".join(genres) turns the list into one string: "Pop, Rock, ..."
    print("\nThe available genres are:", ", ".join(genres))
    genre = input("Enter the genre: ").strip()

    playlist = get_songs_by_genre(songs, genre)
    print(f"\nFound {len(playlist)} song(s) for '{genre}'. Opening the playlist window...")
    display_playlist(f"Generated Playlist - Genre: {genre.title()}", playlist)


if __name__ == "__main__":
    main()
