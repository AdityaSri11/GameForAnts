import thumby
import game as g

STARS = [(5, 3), (20, 12), (41, 7), (60, 18), (12, 26), (35, 31), (66, 35), (50, 24)]

SHIP = [(2, 0), (1, 1), (2, 1), (3, 1), (0, 2), (1, 2), (2, 2), (3, 2), (4, 2),
        (1, 3), (3, 3), (0, 4), (4, 4)]


def draw_background(offset):
    for s in STARS:
        thumby.display.setPixel(s[0], (s[1] + offset) % g.SCREEN_H, 1)


def draw_ship(x, y):
    for p in SHIP:
        thumby.display.setPixel(x + p[0], y + p[1], 1)
