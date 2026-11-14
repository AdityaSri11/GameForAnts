import thumby
import math
import game as g
import standard_enemy
import fast_enemy
import slow_enemy

def update_enemies():
    for e in g.enemies[:]:
        e[1] += e[5]
        offset = int(math.sin(e[1] * e[6]) * e[7])
        e[0] = e[4] + offset

        if e[1] > g.SCREEN_H:
            g.enemies.remove(e)

def update_enemy_bullets():
    pass

def draw_enemies():
    for e in g.enemies:
        if e[2] == "standard":
            spr = thumby.Sprite(5, 5, standard_enemy.BITMAP, e[0], e[1], key=0)
        elif e[2] == "fast":
            spr = thumby.Sprite(5, 5, fast_enemy.BITMAP, e[0], e[1], key=0)
        else:
            spr = thumby.Sprite(5, 5, slow_enemy.BITMAP, e[0], e[1], key=0)
        thumby.display.drawSprite(spr)

    for b in g.enemy_bullets:
        thumby.display.drawFilledRectangle(b[0], b[1], 2, 2, 1)