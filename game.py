import curses
from curses import wrapper
import time


def draw_game(screen, game_win, CELL_ALIVE, CELL_DEAD):
    for row in range(len(screen)):
        for col in range(len(screen[row])):
            char = screen[row][col]
            if char == "+":
                game_win.addstr(row, col, char, CELL_ALIVE)
            else:
                game_win.addstr(row, col, "-", CELL_DEAD)


def game_next_step(screen):
    rows = len(screen)
    cols = len(screen[0])

    new_screen = [["" for _ in range(cols)] for _ in range(rows)]

    for row in range(rows):
        for col in range(cols):
            neighbors = 0

            for dy in [-1, 0, 1]:
                for dx in [-1, 0, 1]:

                    # saltar la propia celda
                    if dx == 0 and dy == 0:
                        continue

                    new_row = row + dy
                    new_col = col + dx

                    # comprobar límites
                    if 0 <= new_row < rows and 0 <= new_col < cols:
                        if screen[new_row][new_col] == "+":
                            neighbors += 1

            # estado actual
            alive = screen[row][col] == "+"

            # reglas del juego
            if alive:
                # sobrevive con 2 o 3 vecinos
                if neighbors == 2 or neighbors == 3:
                    new_screen[row][col] = "+"
                else:
                    new_screen[row][col] = ""

            else:
                # nace con exactamente 3 vecinos
                if neighbors == 3:
                    new_screen[row][col] = "+"
                else:
                    new_screen[row][col] = ""

    return new_screen


def main(stdcr):
    curses.start_color()
    stdcr.clear()

    # COLORS
    curses.init_pair(1, curses.COLOR_WHITE, curses.COLOR_WHITE)
    curses.init_pair(2, curses.COLOR_BLACK, curses.COLOR_BLACK)
    curses.init_pair(3, curses.COLOR_BLUE, curses.COLOR_BLUE)
    curses.init_pair(4, curses.COLOR_WHITE, curses.COLOR_BLACK)
    curses.init_pair(6, curses.COLOR_GREEN, curses.COLOR_BLACK)
    curses.init_pair(7, curses.COLOR_RED, curses.COLOR_BLACK)
    curses.init_pair(8, curses.COLOR_CYAN, curses.COLOR_BLACK)
    curses.init_pair(9, curses.COLOR_BLUE, curses.COLOR_BLACK)
    CELL_ALIVE = curses.color_pair(1)
    CELL_DEAD = curses.color_pair(2)
    CURSOR = curses.color_pair(3)

    WHITE_TEXT = curses.color_pair(4)
    GREEN_TEXT = curses.color_pair(6)
    RED_TEXT = curses.color_pair(7)
    CYAN_TEXT = curses.color_pair(8)
    BLUE_TEXT = curses.color_pair(9)

    # TERMINAL SIZE
    max_rows, max_cols = stdcr.getmaxyx()

    # create border
    stdcr.box()

    # WINDOWS
    game_win_h, game_win_w = max_rows - 3, max_cols - 2
    game_win = curses.newwin(game_win_h, game_win_w, 1, 1)
    controls_win = curses.newwin(1, max_cols - 3, max_rows - 2, 2)
    stdcr.nodelay(True)

    # SCREEN
    s_rows, s_cols = game_win_h - 1, game_win_w - 1
    screen = [["" for j in range(s_cols)] for i in range(s_rows)]

    # CONTROLS
    controls_map = {
        "start": ("s", GREEN_TEXT),
        "pause": ("p", CYAN_TEXT),
        "toggle cell": ("space", WHITE_TEXT),
        "clear": ("c", WHITE_TEXT),
        "change velocity": ("+/-", WHITE_TEXT),
        "exit": ("esc", RED_TEXT),
    }

    # show controls
    controls_win.clear()
    x = 0
    for name, (display_key, color) in controls_map.items():
        text = f"{name}: "
        controls_win.addstr(0, x, text, color | curses.A_ITALIC)
        x += len(text)
        controls_win.addstr(0, x, display_key, color)
        x += len(display_key)
        controls_win.addstr(0, x, "     ")
        x += 5

    # GAME LOOP
    # user input
    cursor = [0, 0]
    run_simulation = False
    last_update = time.time()
    fps = 4 
    while True:
        try:
            key = stdcr.getkey()
        except:
            key = None

        if not run_simulation:
            if key == "KEY_LEFT" or key == "h":
                cursor[0] = max(0, cursor[0] - 1)
            elif key == "KEY_RIGHT" or key == "l":
                cursor[0] = min(s_cols - 1, cursor[0] + 1)
            elif key == "KEY_UP" or key == "k":
                cursor[1] = max(0, cursor[1] - 1)
            elif key == "KEY_DOWN" or key == "j":
                cursor[1] = min(s_rows - 1, cursor[1] + 1)
            elif key == " ":
                screen[cursor[1]][cursor[0]] = "+" if screen[cursor[1]][cursor[0]] == "" else ""
        if key == "s":
            run_simulation = True
        elif key == "p":
            run_simulation = False
        elif key == "c":
            run_simulation = False
            screen = [["" for j in range(s_cols)] for i in range(s_rows)]
        elif key == "+":
            fps += 1
        elif key == "-" and fps > 1:
            fps -= 1
        elif key == "\x1b":
            break

        # UPDATE SIMULATION
        current_time = time.time()

        if run_simulation and current_time - last_update >= 1 / fps:
            screen = game_next_step(screen)
            last_update = current_time

        game_win.clear()

        draw_game(screen, game_win, CELL_ALIVE, CELL_DEAD)
        speed_txt = f"{fps} fps"
        controls_win.addstr(0, (max_cols - 3) - 10 - 1, " " * 10)
        controls_win.addstr(0, (max_cols - 3) - len(speed_txt) - 1, speed_txt, BLUE_TEXT)

        if not run_simulation:
            game_win.addstr(cursor[1], cursor[0], "c", CURSOR)

        stdcr.refresh()
        game_win.refresh()
        controls_win.refresh()


wrapper(main)
