import thumby
import game as g


def update_enemies():
    pass


def update_enemy_bullets():
    pass


def draw_enemies():
    for e in g.enemies:
        thumby.display.drawFilledRectangle(e[0], e[1], 5, 5, 1)
    for b in g.enemy_bullets:
        thumby.display.drawFilledRectangle(b[0], b[1], 2, 2, 1)
