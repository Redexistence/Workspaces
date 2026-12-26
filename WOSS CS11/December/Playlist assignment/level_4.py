# Playlist Generator - Level 4
# A Pygame window for managing song.txt: add songs, remove songs,
# and remove duplicates. Every change is saved to the file right away.

import os
import pygame

# Path to song.txt, in the same folder as this .py file
SCRIPT_FOLDER = os.path.dirname(os.path.abspath(__file__))
LIBRARY_FILE = os.path.join(SCRIPT_FOLDER, "song.txt")

# Colours (red, green, blue)
BACKGROUND = (22, 26, 34)
PANEL = (34, 40, 52)
SELECTED = (55, 70, 95)
BLUE = (72, 169, 255)
RED = (220, 80, 80)
GREEN = (85, 200, 120)
ORANGE = (200, 110, 70)
PURPLE = (120, 110, 210)
WHITE = (240, 244, 248)
GREY = (160, 170, 185)
INPUT_BG = (16, 19, 25)

# Where the song list starts on screen and how many rows fit
LIST_TOP = 240
ROW_HEIGHT = 34
MAX_ROWS = 12


# Reads song.txt and returns a list of songs (one per line, empty lines skipped).
# If the file does not exist yet, it creates an empty one.
def load_songs():
    if not os.path.exists(LIBRARY_FILE):
        open(LIBRARY_FILE, "w").close()
        return []

    songs = []
    with open(LIBRARY_FILE, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line != "":
                songs.append(line)
    return songs


# Writes the whole list back into song.txt, one song per line.
# Opening with "w" erases the old contents first.
def save_songs(songs):
    with open(LIBRARY_FILE, "w", encoding="utf-8") as file:
        for song in songs:
            file.write(song + "\n")


# Checks that the text looks like "Song Title - Artist Name (Genre)".
def is_valid_song(text):
    return " - " in text and "(" in text and text.endswith(")")


# Returns a copy of the list without duplicates, keeping the first copy of
# each song. Capital letters are ignored, so "starboy" and "Starboy" count as the same.
def remove_duplicates(songs):
    unique = []
    seen = []  # lowercase versions of songs we have already kept
    for song in songs:
        if song.lower() not in seen:
            seen.append(song.lower())
            unique.append(song)
    return unique


# Draws a coloured button with its label in the middle.
def draw_button(screen, font, rect, label, colour):
    pygame.draw.rect(screen, colour, rect)
    text = font.render(label, True, (255, 255, 255))
    # Center the text: start at the button's center minus half the text size
    x = rect.centerx - text.get_width() // 2
    y = rect.centery - text.get_height() // 2
    screen.blit(text, (x, y))


def main():
    pygame.init()
    screen = pygame.display.set_mode((940, 700))
    pygame.display.set_caption("Playlist Library Manager - Level 4")
    clock = pygame.time.Clock()

    title_font = pygame.font.Font(None, 32)
    button_font = pygame.font.Font(None, 22)
    body_font = pygame.font.Font(None, 22)
    small_font = pygame.font.Font(None, 18)

    # pygame.Rect(x, y, width, height) stores the position and size of a box.
    # We use these both to draw the boxes and to check what was clicked.
    input_box = pygame.Rect(40, 75, 860, 42)
    add_button = pygame.Rect(40, 130, 180, 42)
    remove_button = pygame.Rect(235, 130, 180, 42)
    dedup_button = pygame.Rect(430, 130, 230, 42)
    quit_button = pygame.Rect(780, 130, 120, 42)

    songs = load_songs()
    typed_text = ""
    selected = -1  # index of the clicked song in the list, -1 means nothing selected
    status = "Type a song ('Title - Artist (Genre)') or click a song, then choose an action."
    status_colour = GREY

    running = True
    # Main loop: handle input, then redraw the window, 30 times per second
    while running:
        action = ""  # which button (or key) the user used this frame

        # ---- Handle events ----
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    typed_text = typed_text[:-1]  # remove the last character
                elif event.key == pygame.K_RETURN:
                    action = "add"  # pressing Enter does the same as the Add button
                elif event.unicode.isprintable():
                    typed_text += event.unicode  # add the typed letter

            # event.button == 1 is the left mouse button
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                # event.pos is where the mouse was clicked.
                # collidepoint() is True when that point is inside the box
                if add_button.collidepoint(event.pos):
                    action = "add"
                elif remove_button.collidepoint(event.pos):
                    action = "remove"
                elif dedup_button.collidepoint(event.pos):
                    action = "dedup"
                elif quit_button.collidepoint(event.pos):
                    running = False
                else:
                    # Check each visible row to see if the click was on a song
                    for i in range(min(len(songs), MAX_ROWS)):
                        row = pygame.Rect(40, LIST_TOP + i * ROW_HEIGHT, 860, 30)
                        if row.collidepoint(event.pos):
                            selected = i
                            typed_text = songs[i]
                            status = f"Selected: {songs[i]}"
                            status_colour = BLUE

        # ---- Do the chosen action ----
        text = typed_text.strip()

        if action == "add":
            if text == "":
                status = "Please type a song before adding."
                status_colour = RED
            elif not is_valid_song(text):
                status = "Invalid format! Use: Song Title - Artist Name (Genre)"
                status_colour = RED
            else:
                songs.append(text)
                save_songs(songs)
                status = f"Added: {text}"
                status_colour = GREEN
                typed_text = ""

        elif action == "remove":
            # Look for a song that matches the typed text (ignoring capitals)
            found = ""
            for song in songs:
                if song.lower() == text.lower():
                    found = song
                    break

            if text == "":
                status = "Type a song name or click a song in the list to remove."
                status_colour = RED
            elif found == "":
                status = "Song not found in the library."
                status_colour = RED
            else:
                songs.remove(found)  # removes the first matching copy
                save_songs(songs)
                status = f"Removed: {found}"
                status_colour = GREEN
                typed_text = ""
                selected = -1

        elif action == "dedup":
            before = len(songs)
            songs = remove_duplicates(songs)
            save_songs(songs)
            status = f"Removed {before - len(songs)} duplicate song(s)."
            status_colour = GREEN
            selected = -1

        # ---- Draw everything ----
        screen.fill(BACKGROUND)
        screen.blit(title_font.render("Music Library Manager (Level 4)", True, WHITE), (40, 25))

        # Text box: show what the user typed, or a grey hint if it is empty
        pygame.draw.rect(screen, INPUT_BG, input_box)
        pygame.draw.rect(screen, BLUE, input_box, 2)  # the 2 means only draw a 2px border
        if typed_text == "":
            screen.blit(body_font.render("Enter song: Song Title - Artist Name (Genre)", True, GREY), (52, 86))
        else:
            screen.blit(body_font.render(typed_text, True, WHITE), (52, 86))

        draw_button(screen, button_font, add_button, "Add Song", BLUE)
        draw_button(screen, button_font, remove_button, "Remove Song", ORANGE)
        draw_button(screen, button_font, dedup_button, "Remove Duplicates", PURPLE)
        draw_button(screen, button_font, quit_button, "Quit", RED)

        screen.blit(small_font.render(status, True, status_colour), (40, 188))
        screen.blit(button_font.render(f"Library Songs ({len(songs)} total):", True, BLUE), (40, 212))

        # Draw the first 12 songs; the selected one gets a lighter background.
        # songs[:MAX_ROWS] means "the first 12 items of the list".
        for i, song in enumerate(songs[:MAX_ROWS]):
            y = LIST_TOP + i * ROW_HEIGHT
            if i == selected:
                row_colour = SELECTED
            else:
                row_colour = PANEL
            pygame.draw.rect(screen, row_colour, (40, y, 860, 30))
            screen.blit(small_font.render(f"{i + 1}. {song}", True, WHITE), (52, y + 7))

        # If there are more songs than fit, say how many are hidden
        if len(songs) > MAX_ROWS:
            more = f"... and {len(songs) - MAX_ROWS} more songs in song.txt"
            screen.blit(small_font.render(more, True, GREY), (40, LIST_TOP + MAX_ROWS * ROW_HEIGHT + 5))

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()


if __name__ == "__main__":
    main()
