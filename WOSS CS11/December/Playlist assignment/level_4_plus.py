"""
Playlist Generator - Level 4+
"""

import os
import random
import pygame


def load_font(size, bold=False):
    """Loads a font safely without triggering Windows SysFont registry int errors."""
    font = pygame.font.Font(None, size)
    if bold:
        font.set_bold(True)
    return font


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LIBRARY_FILE = os.path.join(SCRIPT_DIR, "song.txt")
PLAYLIST_FILE = os.path.join(SCRIPT_DIR, "generated_playlist.txt")


def load_songs(filename=LIBRARY_FILE):
    """Loads non-empty lines from the library text file."""
    if not os.path.exists(filename):
        with open(filename, "w", encoding="utf-8"):
            pass
        return []
    with open(filename, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def save_songs(songs, filename=LIBRARY_FILE):
    """Writes songs to the library text file."""
    with open(filename, "w", encoding="utf-8") as f:
        for song in songs:
            f.write(song + "\n")


def deduplicate_songs(songs):
    """Returns a list of unique songs preserving order."""
    seen = set()
    unique = []
    for s in songs:
        key = s.lower()
        if key not in seen:
            seen.add(key)
            unique.append(s)
    return unique


def filter_songs(songs, mode, query):
    """Filters unique songs by Genre, Artist, or Mix."""
    unique_songs = deduplicate_songs(songs)
    if mode == "Mix":
        return unique_songs

    q = query.strip().lower()
    matched = []
    for song in unique_songs:
        if mode == "Genre" and "(" in song and ")" in song:
            genres_part = song.split("(", 1)[1].split(")", 1)[0]
            genres_list = [g.strip().lower() for g in genres_part.split(",")]
            if q in genres_list:
                matched.append(song)
        elif mode == "Artist" and " - " in song and "(" in song:
            artist_part = song.split(" - ", 1)[1].split("(", 1)[0].strip().lower()
            if q == artist_part:
                matched.append(song)
    return matched


def write_playlist_file(playlist, filename=PLAYLIST_FILE):
    """Replaces any previous playlist file with the newly generated playlist."""
    if os.path.exists(filename):
        os.remove(filename)
    with open(filename, "w", encoding="utf-8") as f:
        for song in playlist:
            f.write(song + "\n")


def read_playlist_file(filename=PLAYLIST_FILE):
    """Reads the generated playlist back from the new text file."""
    if not os.path.exists(filename):
        return []
    with open(filename, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def main():
    pygame.init()
    width, height = 1040, 720
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Playlist Generator Pro - Level 4+")

    BG = (20, 24, 32)
    PANEL = (32, 38, 50)
    CARD = (42, 50, 66)
    ACCENT = (70, 165, 255)
    ACTIVE_TAB = (45, 190, 130)
    WARN = (235, 95, 95)
    TEXT = (242, 245, 250)
    MUTED = (155, 165, 180)
    INPUT_BG = (14, 17, 23)

    title_font = load_font(30, bold=True)
    sub_font = load_font(22, bold=True)
    body_font = load_font(20)
    small_font = load_font(17)

    songs = load_songs()
    generated_playlist = []

    mode = "Mix"
    use_random_count = True
    active_input = "query"
    query_text = ""
    count_text = "6"
    lib_text = ""
    confirm_ready = False

    feedback_msg = "Configure your playlist options below, review your choices, and click Confirm & Save."
    feedback_color = MUTED

    btn_genre = pygame.Rect(30, 80, 135, 38)
    btn_artist = pygame.Rect(175, 80, 135, 38)
    btn_mix = pygame.Rect(320, 80, 135, 38)

    box_query = pygame.Rect(30, 155, 425, 38)

    btn_rand_yes = pygame.Rect(30, 235, 205, 38)
    btn_rand_no = pygame.Rect(250, 235, 205, 38)
    box_count = pygame.Rect(30, 310, 425, 38)

    btn_preview = pygame.Rect(30, 370, 205, 42)
    btn_confirm = pygame.Rect(250, 370, 205, 42)
    btn_reset = pygame.Rect(30, 422, 205, 38)
    btn_quit = pygame.Rect(250, 422, 205, 38)

    box_lib = pygame.Rect(30, 515, 425, 38)
    btn_lib_add = pygame.Rect(30, 563, 135, 36)
    btn_lib_rem = pygame.Rect(175, 563, 135, 36)
    btn_lib_dedup = pygame.Rect(320, 563, 135, 36)

    clock = pygame.time.Clock()
    running = True

    while running:
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    if active_input == "query":
                        query_text = query_text[:-1]
                        confirm_ready = False
                    elif active_input == "count":
                        count_text = count_text[:-1]
                        confirm_ready = False
                    elif active_input == "library":
                        lib_text = lib_text[:-1]
                elif event.unicode.isprintable():
                    if active_input == "query":
                        query_text += event.unicode
                        confirm_ready = False
                    elif active_input == "count" and event.unicode.isdigit():
                        count_text += event.unicode
                        confirm_ready = False
                    elif active_input == "library":
                        lib_text += event.unicode

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if box_query.collidepoint(mouse_pos):
                    active_input = "query"
                elif box_count.collidepoint(mouse_pos):
                    active_input = "count"
                elif box_lib.collidepoint(mouse_pos):
                    active_input = "library"

                elif btn_genre.collidepoint(mouse_pos):
                    mode = "Genre"
                    active_input = "query"
                    confirm_ready = False
                    feedback_msg = "Mode set to Genre. Type a genre name."
                    feedback_color = ACCENT
                elif btn_artist.collidepoint(mouse_pos):
                    mode = "Artist"
                    active_input = "query"
                    confirm_ready = False
                    feedback_msg = "Mode set to Artist. Type an artist name."
                    feedback_color = ACCENT
                elif btn_mix.collidepoint(mouse_pos):
                    mode = "Mix"
                    confirm_ready = False
                    feedback_msg = "Mode set to Mix (all genres/artists)."
                    feedback_color = ACCENT

                elif btn_rand_yes.collidepoint(mouse_pos):
                    use_random_count = True
                    confirm_ready = False
                    feedback_msg = "Playlist size set to Random (5 to 10 songs)."
                    feedback_color = ACCENT
                elif btn_rand_no.collidepoint(mouse_pos):
                    use_random_count = False
                    active_input = "count"
                    confirm_ready = False
                    feedback_msg = "Enter desired number of songs in the count box."
                    feedback_color = ACCENT

                elif btn_preview.collidepoint(mouse_pos):
                    if mode in ("Genre", "Artist") and not query_text.strip():
                        feedback_msg = f"Error: Please enter a {mode.lower()} name first."
                        feedback_color = WARN
                        confirm_ready = False
                    elif not use_random_count and (not count_text.isdigit() or int(count_text) <= 0):
                        feedback_msg = "Error: Please enter a valid positive number of songs."
                        feedback_color = WARN
                        confirm_ready = False
                    else:
                        candidates = filter_songs(songs, mode, query_text)
                        if not candidates:
                            feedback_msg = f"No songs found matching {mode}: '{query_text}'. Change your selection!"
                            feedback_color = WARN
                            confirm_ready = False
                        else:
                            target_n = "Random (5-10)" if use_random_count else f"{count_text} song(s)"
                            detail = f" ({query_text.strip()})" if mode != "Mix" else ""
                            feedback_msg = f"Ready: {mode}{detail} | Size: {target_n} | Found {len(candidates)} matching. Click 'Confirm & Save' or edit."
                            feedback_color = ACTIVE_TAB
                            confirm_ready = True

                elif btn_confirm.collidepoint(mouse_pos):
                    candidates = filter_songs(songs, mode, query_text)
                    if mode in ("Genre", "Artist") and not query_text.strip():
                        feedback_msg = f"Error: Please enter a {mode.lower()} name before generating."
                        feedback_color = WARN
                    elif not candidates:
                        feedback_msg = f"No matching songs for {mode} '{query_text}'. Try another option."
                        feedback_color = WARN
                    else:
                        if use_random_count:
                            desired_count = random.randint(5, 10)
                        else:
                            if not count_text.isdigit() or int(count_text) <= 0:
                                feedback_msg = "Error: Song count must be a positive integer."
                                feedback_color = WARN
                                continue
                            desired_count = int(count_text)

                        actual_count = min(desired_count, len(candidates))
                        chosen_songs = random.sample(candidates, actual_count)

                        write_playlist_file(chosen_songs, PLAYLIST_FILE)
                        generated_playlist = read_playlist_file(PLAYLIST_FILE)
                        confirm_ready = False
                        feedback_msg = f"Saved {len(generated_playlist)} unique song(s) to generated_playlist.txt (previous playlist replaced)."
                        feedback_color = ACTIVE_TAB

                elif btn_reset.collidepoint(mouse_pos):
                    query_text = ""
                    count_text = "6"
                    mode = "Mix"
                    use_random_count = True
                    confirm_ready = False
                    generated_playlist = []
                    feedback_msg = "Cleared selections. Ready to create a new playlist!"
                    feedback_color = ACCENT

                elif btn_quit.collidepoint(mouse_pos):
                    running = False

                elif btn_lib_add.collidepoint(mouse_pos):
                    entry = lib_text.strip()
                    if " - " in entry and "(" in entry and entry.endswith(")"):
                        songs.append(entry)
                        save_songs(songs)
                        lib_text = ""
                        feedback_msg = f"Added to library: {entry}"
                        feedback_color = ACTIVE_TAB
                    else:
                        feedback_msg = "Invalid format! Use: Song Title - Artist Name (Genre)"
                        feedback_color = WARN

                elif btn_lib_rem.collidepoint(mouse_pos):
                    entry = lib_text.strip().lower()
                    matches = [s for s in songs if s.lower() == entry]
                    if matches:
                        songs.remove(matches[0])
                        save_songs(songs)
                        lib_text = ""
                        feedback_msg = f"Removed from library: {matches[0]}"
                        feedback_color = ACTIVE_TAB
                    else:
                        feedback_msg = "Exact song not found in library to remove."
                        feedback_color = WARN

                elif btn_lib_dedup.collidepoint(mouse_pos):
                    before = len(songs)
                    songs = deduplicate_songs(songs)
                    save_songs(songs)
                    feedback_msg = f"Removed {before - len(songs)} duplicate(s) from song.txt."
                    feedback_color = ACTIVE_TAB

        screen.fill(BG)
        screen.blit(title_font.render("Playlist Generator Pro (Level 4+)", True, TEXT), (30, 20))

        pygame.draw.rect(screen, PANEL, (20, 60, 445, 560), border_radius=10)

        for rect, label in [(btn_genre, "Genre"), (btn_artist, "Artist"), (btn_mix, "Mix")]:
            col = ACTIVE_TAB if mode == label else CARD
            pygame.draw.rect(screen, col, rect, border_radius=6)
            lbl = sub_font.render(label, True, TEXT)
            screen.blit(lbl, (rect.centerx - lbl.get_width() // 2, rect.centery - lbl.get_height() // 2))

        screen.blit(small_font.render("Genre or Artist Name (ignored for Mix):", True, MUTED), (30, 132))
        pygame.draw.rect(screen, INPUT_BG, box_query, border_radius=6)
        pygame.draw.rect(screen, ACCENT if active_input == "query" else CARD, box_query, 2, border_radius=6)
        q_disp = query_text if query_text else ("Not required for Mix" if mode == "Mix" else f"Enter {mode}...")
        screen.blit(body_font.render(q_disp, True, TEXT if query_text else MUTED), (box_query.x + 10, box_query.y + 10))

        screen.blit(small_font.render("Number of Songs:", True, MUTED), (30, 212))
        pygame.draw.rect(screen, ACTIVE_TAB if use_random_count else CARD, btn_rand_yes, border_radius=6)
        lbl_ry = body_font.render("Random (5 - 10)", True, TEXT)
        screen.blit(lbl_ry, (btn_rand_yes.centerx - lbl_ry.get_width() // 2, btn_rand_yes.centery - lbl_ry.get_height() // 2))

        pygame.draw.rect(screen, ACTIVE_TAB if not use_random_count else CARD, btn_rand_no, border_radius=6)
        lbl_rn = body_font.render("Choose Count", True, TEXT)
        screen.blit(lbl_rn, (btn_rand_no.centerx - lbl_rn.get_width() // 2, btn_rand_no.centery - lbl_rn.get_height() // 2))

        screen.blit(small_font.render("Custom Song Count (if 'Choose Count' is active):", True, MUTED), (30, 287))
        pygame.draw.rect(screen, INPUT_BG, box_count, border_radius=6)
        pygame.draw.rect(screen, ACCENT if active_input == "count" else CARD, box_count, 2, border_radius=6)
        screen.blit(body_font.render(count_text, True, TEXT if not use_random_count else MUTED), (box_count.x + 10, box_count.y + 10))

        pygame.draw.rect(screen, ACCENT, btn_preview, border_radius=6)
        lbl_pv = sub_font.render("1. Review Choices", True, TEXT)
        screen.blit(lbl_pv, (btn_preview.centerx - lbl_pv.get_width() // 2, btn_preview.centery - lbl_pv.get_height() // 2))

        confirm_col = ACTIVE_TAB if confirm_ready else (60, 120, 95)
        pygame.draw.rect(screen, confirm_col, btn_confirm, border_radius=6)
        lbl_cf = sub_font.render("2. Confirm & Save", True, TEXT)
        screen.blit(lbl_cf, (btn_confirm.centerx - lbl_cf.get_width() // 2, btn_confirm.centery - lbl_cf.get_height() // 2))

        pygame.draw.rect(screen, CARD, btn_reset, border_radius=6)
        lbl_rs = body_font.render("New Playlist", True, TEXT)
        screen.blit(lbl_rs, (btn_reset.centerx - lbl_rs.get_width() // 2, btn_reset.centery - lbl_rs.get_height() // 2))

        pygame.draw.rect(screen, WARN, btn_quit, border_radius=6)
        lbl_qt = body_font.render("Quit", True, TEXT)
        screen.blit(lbl_qt, (btn_quit.centerx - lbl_qt.get_width() // 2, btn_quit.centery - lbl_qt.get_height() // 2))

        screen.blit(small_font.render("Library Editor ('Title - Artist (Genre)'):", True, MUTED), (30, 492))
        pygame.draw.rect(screen, INPUT_BG, box_lib, border_radius=6)
        pygame.draw.rect(screen, ACCENT if active_input == "library" else CARD, box_lib, 2, border_radius=6)
        l_disp = lib_text if lib_text else "Type song to add or remove..."
        screen.blit(body_font.render(l_disp, True, TEXT if lib_text else MUTED), (box_lib.x + 10, box_lib.y + 10))

        for rect, lbl_txt in [(btn_lib_add, "Add"), (btn_lib_rem, "Remove"), (btn_lib_dedup, "Deduplicate")]:
            pygame.draw.rect(screen, CARD, rect, border_radius=6)
            s = small_font.render(lbl_txt, True, TEXT)
            screen.blit(s, (rect.centerx - s.get_width() // 2, rect.centery - s.get_height() // 2))

        pygame.draw.rect(screen, PANEL, (485, 60, 535, 560), border_radius=10)
        screen.blit(sub_font.render("Generated Playlist (generated_playlist.txt)", True, ACCENT), (505, 78))

        if not generated_playlist:
            screen.blit(body_font.render("No playlist generated yet.", True, MUTED), (505, 120))
            screen.blit(small_font.render(f"Library currently holds {len(songs)} songs in song.txt.", True, MUTED), (505, 150))
        else:
            y_pos = 115
            for idx, song in enumerate(generated_playlist[:11], start=1):
                pygame.draw.rect(screen, CARD, (505, y_pos, 495, 34), border_radius=5)
                screen.blit(small_font.render(f"{idx}. {song}", True, TEXT), (515, y_pos + 9))
                y_pos += 40

        pygame.draw.rect(screen, PANEL, (20, 635, 1000, 55), border_radius=8)
        screen.blit(body_font.render(feedback_msg, True, feedback_color), (35, 653))

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()


if __name__ == "__main__":
    main()