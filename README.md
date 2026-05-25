# Conway's Game of Life (Terminal Edition)

A terminal-based implementation of Conway's Game of Life made with Python and `curses`.

## Features

- Interactive grid editor
- Real-time simulation
- Adjustable simulation speed (FPS)
- Keyboard controls
- Colored terminal UI
- Infinite simulation loop
- Pause and resume support

---

## Requirements

- Python 3.x
- A terminal compatible with `curses`

### Linux / macOS
`curses` is included by default.

### Windows
Install windows-curses:

```bash
pip install windows-curses
````

---

## Run the project

```bash
python main.py
```

---

## Controls

| Key                          | Action           |
| ---------------------------- | ---------------- |
| Arrow Keys / `h` `j` `k` `l` | Move cursor      |
| `space`                      | Toggle cell      |
| `s`                          | Start simulation |
| `p`                          | Pause simulation |
| `+`                          | Increase FPS     |
| `-`                          | Decrease FPS     |
| `c`                          | Clear board      |
| `esc`                        | Exit             |

---

## Conway's Game of Life Rules

### Alive cells

* Fewer than 2 neighbors → dies
* 2 or 3 neighbors → survives
* More than 3 neighbors → dies

### Dead cells

* Exactly 3 neighbors → becomes alive

---

## Project Structure

```text
main.py
```

### Main Functions

| Function           | Description                         |
| ------------------ | ----------------------------------- |
| `draw_game()`      | Draws the grid                      |
| `game_next_step()` | Calculates next simulation state    |
| `main()`           | Handles UI, controls, and game loop |
