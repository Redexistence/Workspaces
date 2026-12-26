# Playlist Generator - Level 4+
# The full playlist generator in one Pygame window:
#   - make a playlist by Mix (all songs), Genre, or Artist
#   - pick a random size (5-10 songs) or type your own number
#   - review your choices, then confirm to save generated_playlist.txt
#   - add, remove, and de-duplicate songs in song.txt

import os
import random
import pygame

# File paths, built from the folder this .py file is in
SCRIPT_FOLDER = os.path.dirname(os.path.abspath(__file__))
LIBRARY_FILE = os.path.join(SCRIPT_FOLDER, "song.txt")
PLAYLIST_FILE = os.path.join(SCRIPT_FOLDER, "generated_playlist.txt")

# Colours (red, green, blue)
BACKGROUND = (20, 24, 32)
PANEL = (32, 38, 50)
CARD = (42, 50, 66)
BLUE = (70, 165, 255)
GREEN = (45, 190, 130)
DARK_GREEN = (60, 120, 95)
RED = (235, 95, 95)
WHITE = (242, 245, 250)
GREY = (155, 165, 180)
INPUT_BG = (14, 17, 23)


# Reads a text file and returns its lines as a list (empty lines skipped).
# If the file does not exist yet, it creates an empty one.
def load_songs(filename):
    if not os.path.exists(filename):
        open(filename, "w").close()
        return []

    songs = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line != "":
                songs.append(line)
    return songs


# Writes a list of songs to a file, one per line.
# "w" mode erases the old file first, so the new list replaces the old one.
# Used for both song.txt and generated_playlist.txt.
def save_songs(songs, filename):
    with open(filename, "w", encoding="utf-8") as file:
        for song in songs:
            file.write(song + "\n")


# Checks that the text looks like "Song Title - Artist Name (Genre)".
def is_valid_song(text):
    return " - " in text and "(" in text and text.endswith(")")


# Returns a copy of the list without duplicates (capital letters ignored).
def remove_duplicates(songs):
    unique = []
    seen = []  # lowercase versions of the songs we already kept
    for song in songs:
        if song.lower() not in seen:
            seen.append(song.lower())
            unique.append(song)
    return unique


# "Starboy - The Weeknd (Pop, R&B)" -> ["pop", "r&b"]
def get_genres(song):
    if "(" not in song:
        return []
    inside = song.split("(")[1].replace(")", "")
    genres = []
    for genre in inside.split(","):
        genres.append(genre.strip().lower())
    return genres


# "Starboy - The Weeknd (Pop, R&B)" -> "the weeknd"
def get_artist(song):
    if " - " not in song:
        return ""
    return song.split(" - ")[1].split("(")[0].strip().lower()


# Returns the songs that fit the chosen mode:
#   "Mix"    -> every song
#   "Genre"  -> songs that have the typed genre
#   "Artist" -> songs by the typed artist
# Duplicates are removed first so a playlist never has the same song twice.
def filter_songs(songs, mode, search):
    songs = remove_duplicates(songs)
    if mode == "Mix":
        return songs

    search = search.strip().lower()
    matches = []
    for song in songs:
        if mode == "Genre" and search in get_genres(song):
            matches.append(song)
        elif mode == "Artist" and search == get_artist(song):
            matches.append(song)
    return matches


# Draws a coloured button with its label centered on it.
def draw_button(screen, font, rect, label, colour):
    pygame.draw.rect(screen, colour, rect)
    text = font.render(label, True, WHITE)
    x = rect.centerx - text.get_width() // 2
    y = rect.centery - text.get_height() // 2
    screen.blit(text, (x, y))


# Draws a text box. Shows the typed text, or a grey hint when it is empty.
# The border is blue when this is the box the user is typing in.
def draw_text_box(screen, font, rect, text, hint, is_active):
    pygame.draw.rect(screen, INPUT_BG, rect)
    if is_active:
        border = BLUE
    else:
        border = CARD
    pygame.draw.rect(screen, border, rect, 2)  # 2 = only draw a 2px outline

    if text == "":
        screen.blit(font.render(hint, True, GREY), (rect.x + 10, rect.y + 10))
    else:
        screen.blit(font.render(text, True, WHITE), (rect.x + 10, rect.y + 10))


def main():
    pygame.init()
    screen = pygame.display.set_mode((1040, 720))
    pygame.display.set_caption("Playlist Generator Pro - Level 4+")
    clock = pygame.time.Clock()

    title_font = pygame.font.Font(None, 30)
    button_font = pygame.font.Font(None, 22)
    body_font = pygame.font.Font(None, 20)
    small_font = pygame.font.Font(None, 17)

    # Left panel: buttons and text boxes. pygame.Rect(x, y, width, height)
    genre_button = pygame.Rect(30, 80, 135, 38)
    artist_button = pygame.Rect(175, 80, 135, 38)
    mix_button = pygame.Rect(320, 80, 135, 38)
    search_box = pygame.Rect(30, 155, 425, 38)
    random_button = pygame.Rect(30, 235, 205, 38)
    choose_button = pygame.Rect(250, 235, 205, 38)
    count_box = pygame.Rect(30, 310, 425, 38)
    review_button = pygame.Rect(30, 370, 205, 42)
    confirm_button = pygame.Rect(250, 370, 205, 42)
    new_button = pygame.Rect(30, 422, 205, 38)
    quit_button = pygame.Rect(250, 422, 205, 38)
    library_box = pygame.Rect(30, 515, 425, 38)
    lib_add_button = pygame.Rect(30, 563, 135, 36)
    lib_remove_button = pygame.Rect(175, 563, 135, 36)
    lib_dedup_button = pygame.Rect(320, 563, 135, 36)

    # Pairs each button with the name of the action it does.
    # When a click lands on a button, we look up its action here.
    buttons = [
        (genre_button, "Genre"), (artist_button, "Artist"), (mix_button, "Mix"),
        (random_button, "random"), (choose_button, "choose"),
        (review_button, "review"), (confirm_button, "confirm"),
        (new_button, "new"), (quit_button, "quit"),
        (lib_add_button, "lib_add"), (lib_remove_button, "lib_remove"),
        (lib_dedup_button, "lib_dedup"),
    ]

    # The three text boxes. "texts" holds what is typed in each one, and
    # "active" is the name of the box the keyboard is currently typing into.
    boxes = {"search": search_box, "count": count_box, "library": library_box}
    texts = {"search": "", "count": "6", "library": ""}
    active = "search"

    songs = load_songs(LIBRARY_FILE)
    playlist = []          # the last playlist we generated
    mode = "Mix"           # "Mix", "Genre" or "Artist"
    use_random = True      # True = random 5-10 songs, False = use the count box
    ready = False          # True after "Review Choices" passes, needed to save
    message = "Choose your options, click Review Choices, then Confirm & Save."
    message_colour = GREY

    running = True
    # Main loop: handle input, do the action, redraw. Runs 30 times per second.
    while running:
        action = ""

        # ---- Handle events ----
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    texts[active] = texts[active][:-1]
                elif event.unicode.isprintable():
                    # The count box only accepts digits
                    if active != "count" or event.unicode.isdigit():
                        texts[active] += event.unicode
                # Changing the search or count means the user must review again
                if active != "library":
                    ready = False

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                # Clicking a text box makes it the active one
                for name in boxes:
                    if boxes[name].collidepoint(event.pos):
                        active = name
                # Find which button (if any) was clicked
                for rect, name in buttons:
                    if rect.collidepoint(event.pos):
                        action = name

        # ---- Do the chosen action ----
        search = texts["search"].strip()
        count = texts["count"]
        library_text = texts["library"].strip()

        # Mode buttons: remember the new mode
        if action in ("Genre", "Artist", "Mix"):
            mode = action
            ready = False
            message_colour = BLUE
            if mode == "Mix":
                message = "Mode set to Mix (all genres and artists)."
            else:
                active = "search"
                message = f"Mode set to {mode}. Type a {mode.lower()} name."

        elif action == "random":
            use_random = True
            ready = False
            message = "Playlist size set to Random (5 to 10 songs)."
            message_colour = BLUE

        elif action == "choose":
            use_random = False
            active = "count"
            ready = False
            message = "Type the number of songs in the count box."
            message_colour = BLUE

        # Review step: check the choices before anything is saved
        elif action == "review":
            matches = filter_songs(songs, mode, search)
            message_colour = RED
            if mode != "Mix" and search == "":
                message = f"Error: Please enter a {mode.lower()} name first."
            elif not use_random and (count == "" or int(count) == 0):
                message = "Error: Please enter a number of songs bigger than 0."
            elif len(matches) == 0:
                message = f"No songs found for {mode}: '{search}'. Change your selection!"
            else:
                if use_random:
                    size = "Random (5-10)"
                else:
                    size = f"{count} song(s)"
                message = f"Ready: {mode} | Size: {size} | {len(matches)} matching. Click Confirm & Save."
                message_colour = GREEN
                ready = True

        # Confirm step: pick random songs and save them to the playlist file
        elif action == "confirm":
            if not ready:
                message = "Click Review Choices first."
                message_colour = RED
            else:
                matches = filter_songs(songs, mode, search)
                if use_random:
                    how_many = random.randint(5, 10)
                else:
                    how_many = int(count)
                # Can't pick more songs than there are matches
                how_many = min(how_many, len(matches))
                # random.sample picks songs in a random order with no repeats
                playlist = random.sample(matches, how_many)
                save_songs(playlist, PLAYLIST_FILE)
                ready = False
                message = f"Saved {len(playlist)} song(s) to generated_playlist.txt (old playlist replaced)."
                message_colour = GREEN

        # Reset everything to start a new playlist
        elif action == "new":
            texts["search"] = ""
            texts["count"] = "6"
            mode = "Mix"
            use_random = True
            ready = False
            playlist = []
            message = "Cleared. Ready to make a new playlist!"
            message_colour = BLUE

        elif action == "quit":
            running = False

        # Library editor: add the typed song to song.txt
        elif action == "lib_add":
            if is_valid_song(library_text):
                songs.append(library_text)
                save_songs(songs, LIBRARY_FILE)
                texts["library"] = ""
                ready = False
                message = f"Added to library: {library_text}"
                message_colour = GREEN
            else:
                message = "Invalid format! Use: Song Title - Artist Name (Genre)"
                message_colour = RED

        # Library editor: remove the typed song from song.txt
        elif action == "lib_remove":
            found = ""
            for song in songs:
                if song.lower() == library_text.lower():
                    found = song
                    break
            if found != "":
                songs.remove(found)
                save_songs(songs, LIBRARY_FILE)
                texts["library"] = ""
                ready = False
                message = f"Removed from library: {found}"
                message_colour = GREEN
            else:
                message = "That exact song is not in the library."
                message_colour = RED

        # Library editor: remove duplicate songs from song.txt
        elif action == "lib_dedup":
            before = len(songs)
            songs = remove_duplicates(songs)
            save_songs(songs, LIBRARY_FILE)
            message = f"Removed {before - len(songs)} duplicate(s) from song.txt."
            message_colour = GREEN

        # ---- Draw everything ----
        screen.fill(BACKGROUND)
        screen.blit(title_font.render("Playlist Generator Pro (Level 4+)", True, WHITE), (30, 20))

        # Left panel
        pygame.draw.rect(screen, PANEL, (20, 60, 445, 560))

        # Mode buttons: the chosen mode is green, the others are grey-blue
        for rect, name in [(genre_button, "Genre"), (artist_button, "Artist"), (mix_button, "Mix")]:
            if mode == name:
                draw_button(screen, button_font, rect, name, GREEN)
            else:
                draw_button(screen, button_font, rect, name, CARD)

        screen.blit(small_font.render("Genre or Artist Name (ignored for Mix):", True, GREY), (30, 132))
        if mode == "Mix":
            hint = "Not needed for Mix"
        else:
            hint = f"Enter {mode}..."
        draw_text_box(screen, body_font, search_box, texts["search"], hint, active == "search")

        # Size buttons: whichever option is on is green
        screen.blit(small_font.render("Number of Songs:", True, GREY), (30, 212))
        if use_random:
            draw_button(screen, body_font, random_button, "Random (5 - 10)", GREEN)
            draw_button(screen, body_font, choose_button, "Choose Count", CARD)
        else:
            draw_button(screen, body_font, random_button, "Random (5 - 10)", CARD)
            draw_button(screen, body_font, choose_button, "Choose Count", GREEN)

        screen.blit(small_font.render("Custom Song Count (if 'Choose Count' is on):", True, GREY), (30, 287))
        draw_text_box(screen, body_font, count_box, texts["count"], "", active == "count")

        draw_button(screen, button_font, review_button, "1. Review Choices", BLUE)
        # Confirm is bright green only after a successful review
        if ready:
            draw_button(screen, button_font, confirm_button, "2. Confirm & Save", GREEN)
        else:
            draw_button(screen, button_font, confirm_button, "2. Confirm & Save", DARK_GREEN)
        draw_button(screen, body_font, new_button, "New Playlist", CARD)
        draw_button(screen, body_font, quit_button, "Quit", RED)

        screen.blit(small_font.render("Library Editor ('Title - Artist (Genre)'):", True, GREY), (30, 492))
        draw_text_box(screen, body_font, library_box, texts["library"],
                      "Type song to add or remove...", active == "library")
        draw_button(screen, small_font, lib_add_button, "Add", CARD)
        draw_button(screen, small_font, lib_remove_button, "Remove", CARD)
        draw_button(screen, small_font, lib_dedup_button, "Deduplicate", CARD)

        # Right panel: the generated playlist
        pygame.draw.rect(screen, PANEL, (485, 60, 535, 560))
        screen.blit(button_font.render("Generated Playlist (generated_playlist.txt)", True, BLUE), (505, 78))

        if len(playlist) == 0:
            screen.blit(body_font.render("No playlist generated yet.", True, GREY), (505, 120))
            screen.blit(small_font.render(f"song.txt has {len(songs)} songs.", True, GREY), (505, 150))
        else:
            # Show up to 11 songs, each 40 pixels below the last
            y = 115
            for number, song in enumerate(playlist[:11], 1):
                pygame.draw.rect(screen, CARD, (505, y, 495, 34))
                screen.blit(small_font.render(f"{number}. {song}", True, WHITE), (515, y + 9))
                y += 40
            if len(playlist) > 11:
                more = f"... and {len(playlist) - 11} more in generated_playlist.txt"
                screen.blit(small_font.render(more, True, GREY), (505, y))

        # Bottom bar: the latest message
        pygame.draw.rect(screen, PANEL, (20, 635, 1000, 55))
        screen.blit(body_font.render(message, True, message_colour), (35, 653))

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()


if __name__ == "__main__":
    main()
