"""
Playlist Generator - Level 4
"""

import os
import pygame


def load_font(size, bold=False):
    """Loads a font safely without triggering Windows SysFont registry int errors."""
    font = pygame.font.Font(None, size)
    if bold:
        font.set_bold(True)
    return font


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LIBRARY_FILE = os.path.join(SCRIPT_DIR, "song.txt")


def load_songs(filename=LIBRARY_FILE):
    """Loads all songs from the text file."""
    if not os.path.exists(filename):
        with open(filename, "w", encoding="utf-8"):
            pass
        return []
    with open(filename, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def save_songs(songs, filename=LIBRARY_FILE):
    """Writes the list of songs back to the text file."""
    with open(filename, "w", encoding="utf-8") as f:
        for song in songs:
            f.write(song + "\n")


def validate_song_format(song_text):
    """Checks if input follows 'Song Title - Artist Name (Genre)' format."""
    return " - " in song_text and "(" in song_text and song_text.endswith(")")


def main():
    pygame.init()
    width, height = 940, 700
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Playlist Library Manager - Level 4")

    BG = (22, 26, 34)
    PANEL = (34, 40, 52)
    ACCENT = (72, 169, 255)
    ACCENT_HOVER = (102, 189, 255)
    DANGER = (220, 80, 80)
    SUCCESS = (85, 200, 120)
    TEXT = (240, 244, 248)
    MUTED = (160, 170, 185)
    INPUT_BG = (16, 19, 25)

    title_font = load_font(32, bold=True)
    btn_font = load_font(22, bold=True)
    body_font = load_font(22)
    small_font = load_font(18)

    songs = load_songs()
    input_text = ""
    status_message = "Type a song ('Title - Artist (Genre)') or click a song to select, then choose an action."
    status_color = MUTED
    selected_index = -1

    btn_add = pygame.Rect(40, 130, 180, 42)
    btn_remove = pygame.Rect(235, 130, 180, 42)
    btn_dedup = pygame.Rect(430, 130, 230, 42)
    btn_quit = pygame.Rect(780, 130, 120, 42)
    input_box = pygame.Rect(40, 75, 860, 42)

    clock = pygame.time.Clock()
    running = True

    while running:
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    input_text = input_text[:-1]
                elif event.key == pygame.K_RETURN:
                    cleaned = input_text.strip()
                    if validate_song_format(cleaned):
                        songs.append(cleaned)
                        save_songs(songs)
                        status_message = f"Added: {cleaned}"
                        status_color = SUCCESS
                        input_text = ""
                    else:
                        status_message = "Invalid format! Use: Song Title - Artist Name (Genre)"
                        status_color = DANGER
                else:
                    if event.unicode.isprintable():
                        input_text += event.unicode

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if btn_add.collidepoint(mouse_pos):
                    cleaned = input_text.strip()
                    if not cleaned:
                        status_message = "Please type a song before clicking Add."
                        status_color = DANGER
                    elif not validate_song_format(cleaned):
                        status_message = "Format error! Use: Song Title - Artist Name (Genre)"
                        status_color = DANGER
                    else:
                        songs.append(cleaned)
                        save_songs(songs)
                        status_message = "The song has been successfully added to the library."
                        status_color = SUCCESS
                        input_text = ""

                elif btn_remove.collidepoint(mouse_pos):
                    cleaned = input_text.strip()
                    if cleaned:
                        matches = [s for s in songs if s.lower() == cleaned.lower()]
                        if matches:
                            songs.remove(matches[0])
                            save_songs(songs)
                            status_message = f"Removed: {matches[0]}"
                            status_color = SUCCESS
                            input_text = ""
                            selected_index = -1
                        else:
                            status_message = "Song not found in library."
                            status_color = DANGER
                    elif 0 <= selected_index < len(songs):
                        removed = songs.pop(selected_index)
                        save_songs(songs)
                        status_message = f"Removed: {removed}"
                        status_color = SUCCESS
                        selected_index = -1
                    else:
                        status_message = "Type a song name or click a song in the list to remove."
                        status_color = DANGER

                elif btn_dedup.collidepoint(mouse_pos):
                    original_count = len(songs)
                    seen = set()
                    unique_songs = []
                    for s in songs:
                        key = s.lower()
                        if key not in seen:
                            seen.add(key)
                            unique_songs.append(s)
                    removed_count = original_count - len(unique_songs)
                    songs = unique_songs
                    save_songs(songs)
                    selected_index = -1
                    status_message = f"Removed {removed_count} duplicate song(s) from the library."
                    status_color = SUCCESS

                elif btn_quit.collidepoint(mouse_pos):
                    running = False

                else:
                    list_y_start = 240
                    for idx in range(min(len(songs), 12)):
                        row_rect = pygame.Rect(40, list_y_start + idx * 34, 860, 30)
                        if row_rect.collidepoint(mouse_pos):
                            selected_index = idx
                            input_text = songs[idx]
                            status_message = f"Selected: {songs[idx]}"
                            status_color = ACCENT

        screen.fill(BG)
        header = title_font.render("Music Library Manager (Level 4)", True, TEXT)
        screen.blit(header, (40, 25))

        pygame.draw.rect(screen, INPUT_BG, input_box, border_radius=6)
        pygame.draw.rect(screen, ACCENT, input_box, 2, border_radius=6)
        placeholder = input_text if input_text else "Enter song: Song Title - Artist Name (Genre)"
        txt_color = TEXT if input_text else MUTED
        input_surf = body_font.render(placeholder, True, txt_color)
        screen.blit(input_surf, (input_box.x + 12, input_box.y + 11))

        buttons = [
            (btn_add, "Add Song", ACCENT),
            (btn_remove, "Remove Song", (200, 110, 70)),
            (btn_dedup, "Remove Duplicates", (120, 110, 210)),
            (btn_quit, "Quit", DANGER),
        ]
        for rect, label, base_col in buttons:
            col = ACCENT_HOVER if rect.collidepoint(mouse_pos) and base_col == ACCENT else base_col
            pygame.draw.rect(screen, col, rect, border_radius=6)
            lbl_surf = btn_font.render(label, True, (255, 255, 255))
            screen.blit(lbl_surf, (rect.centerx - lbl_surf.get_width() // 2, rect.centery - lbl_surf.get_height() // 2))

        status_surf = small_font.render(status_message, True, status_color)
        screen.blit(status_surf, (40, 188))

        lib_hdr = btn_font.render(f"Library Songs ({len(songs)} total):", True, ACCENT)
        screen.blit(lib_hdr, (40, 212))

        list_y = 240
        for idx, song in enumerate(songs[:12]):
            row_rect = pygame.Rect(40, list_y + idx * 34, 860, 30)
            row_bg = (55, 70, 95) if idx == selected_index else PANEL
            pygame.draw.rect(screen, row_bg, row_rect, border_radius=4)
            song_surf = small_font.render(f"{idx + 1}. {song}", True, TEXT)
            screen.blit(song_surf, (52, list_y + idx * 34 + 7))

        if len(songs) > 12:
            more_surf = small_font.render(f"... and {len(songs) - 12} more songs in song.txt", True, MUTED)
            screen.blit(more_surf, (40, list_y + 12 * 34 + 5))

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()


if __name__ == "__main__":
    main()