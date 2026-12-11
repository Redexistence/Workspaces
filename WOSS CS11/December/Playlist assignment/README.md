# 🎵 Pygame Playlist Generator

A collection of progressively more advanced playlist assignments built with Python and Pygame. Each level introduces new features, from displaying a preset song library to creating and managing playlists through a graphical interface.

## 📁 Project Files

| File | Description |
|---|---|
| `level_2.py` | Displays a preset library of songs in the console. |
| `level_3.py` | Uses Pygame to show a graphical playlist filtered by genre. |
| `level_3_plus.py` | Adds console search support for both genre and artist. |
| `level_4_minus.py` | Loads songs from `song.txt` and filters them by genre or artist. |
| `level_4.py` | Provides a graphical music-library manager for adding, removing, and deduplicating songs. |
| `level_4_plus.py` | Offers the complete graphical playlist generator with filtering, randomization, playlist saving, and library editing. |
| `song.txt` | Stores the music library using the `Song Title - Artist Name (Genre)` format. |
| `generated_playlist.txt` | Created by Level 4+ to store the most recently generated playlist. |

## 🚀 Levels

### Level 2

- Defines a preset song library.
- Prints all available songs to the console.
- Demonstrates basic lists and functions.

### Level 3

- Displays the preset library in the console.
- Filters songs by a genre entered by the user.
- Opens a Pygame window containing the matching songs.

### Level 3+

- Allows users to search by **genre** or **artist/singer**.
- Prints matching results in the console.
- Displays the generated results in a Pygame window.

### Level 4-

- Loads songs directly from `song.txt`.
- Filters the library by genre or artist.
- Displays matching or not-found results in Pygame.

### Level 4

- Opens a graphical music-library manager.
- Adds songs in `Song Title - Artist Name (Genre)` format.
- Removes a song by typing or selecting it.
- Removes duplicate entries and saves all changes to `song.txt`.

### Level 4+

- Combines library management with playlist generation.
- Generates playlists by **mix**, **genre**, or **artist**.
- Supports random playlist sizes or a custom song count.
- Includes a review step before saving.
- Replaces `generated_playlist.txt` with the newly generated playlist.
- Provides in-app controls for adding, removing, and deduplicating library songs.

## 📝 Song Format

Add songs to `song.txt` using this format:

```text
Song Title - Artist Name (Genres)
```

For example:

```text
Blinding Lights - The Weeknd (Pop, Synth-pop)
Bohemian Rhapsody - Queen (Rock, Classic Rock)
```

## ▶️ Running a Level

Run any level from the project folder:

```bash
python level_2.py
python level_3.py
python level_3_plus.py
python level_4_minus.py
python level_4.py
python level_4_plus.py
```

Make sure Pygame is installed:

```bash
pip install pygame
```

Close the Pygame window to finish a graphical program.