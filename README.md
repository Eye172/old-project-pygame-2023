# old-project-pygame-2023

> **ARCHIVED** — This is an old student project from 2023. It is no longer maintained and is kept here for historical reference only.

---

## About

A 2D side-scrolling action game built with **Python + Pygame** as part of the [Kodland](https://kodland.org) coding school program (2023).

The player controls a character who can walk, jump, and shoot spear projectiles at knight enemies. The game features animated sprites, dynamic background changes tied to the score, a heart-based HP system, and background music.

## Gameplay

| Control | Action          |
|---------|-----------------|
| `A`     | Move left       |
| `D`     | Move right      |
| `Space` | Jump            |
| `X`     | Shoot projectile|
| `Q`     | Quit (in menu)  |
| `E`     | Start game      |

- Survive as long as possible against incoming knight enemies
- Enemy speed increases over time
- 3 lives (hearts) — lose them all and it's Game Over

## Project Structure

```
PYGAME/
├── Pygame_Game_N1.py         # Main game file
├── CODE_*.py                 # Older/experimental versions
├── BG_*.jpg                  # Background images
├── MN_*.jpg                  # Menu images
├── R1-R6.png / L1-L6.png    # Player walk animation frames (right/left)
├── Knight_R*.png / L*.png   # Enemy animation frames
├── Nameless_Spear_R/L.png   # Projectile sprites
├── Watcher_1.png             # Additional enemy sprite
├── CHAR_1.png                # Player idle sprite
├── BULLET_1.png              # Bullet sprite
├── RUNE_1.png / STAR_1.jpg  # Misc assets
├── Pla_*.png / WU_*.png     # UI/misc sprites
├── music1.mp3 / music2.mp3  # Background music
```

## Requirements

```
python >= 3.8
pygame >= 2.0
```

Install dependencies:

```bash
pip install pygame
```

## Run

```bash
python Pygame_Game_N1.py
```

---

## Notes

- The code was written during early learning stages — expect rough edges, global variables, and incomplete features.
- `CODE_18471248.py`, `CODE_23141979051.py`, `CODE_vdfsz124124.py`, `CODE_wef23908920.py` are earlier draft versions saved during development.
- The game loop / menu flow has known issues (menu and game loop are not properly connected).

---

*Archived 2026 · Originally written in 2023*


---

<sub>Account history: Magitcian172 → Eye172 (same developer). [Authorship note](AUTHORSHIP.md).</sub>
