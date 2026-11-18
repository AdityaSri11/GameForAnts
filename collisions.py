import game as g
import thumby

from player_logic import BULLET_SIZE

ENEMY_SIZE = 5
ENEMY_BULLET_SIZE = 2

# points per enemy type, placeholder values until the team decides
POINTS = {"standard": 10, "fast": 20, "slow": 30}


def overlap(ax, ay, aw, ah, bx, by, bw, bh):
    return ax < bx + bw and bx < ax + aw and ay < by + bh and by < ay + ah


def check_collisions():
    if g.invincible > 0:
        g.invincible -= 1

    # player bullets vs enemies
    i = len(g.player_bullets) - 1
    while i >= 0:
        b = g.player_bullets[i]
        for e in g.enemies:
            if overlap(b[0], b[1], BULLET_SIZE, BULLET_SIZE, e[0], e[1], ENEMY_SIZE, ENEMY_SIZE):
                e[3] -= 1
                g.player_bullets.pop(i)
                break
        i -= 1

    # enemies that ran out of health give points and a sound
    old_count = len(g.enemies)
    for e in g.enemies:
        if e[3] <= 0:
            g.score += POINTS.get(e[2], 10)
    g.enemies[:] = [e for e in g.enemies if e[3] > 0]
    if len(g.enemies) < old_count:
        thumby.audio.play(420, 70)

    # enemies and boss bullets vs player, one hit then a short invincibility
    if g.invincible > 0:
        return

    px = g.player[0]
    py = g.player[1]
    ps = g.PLAYER_SIZE
    hit = False

    for e in g.enemies:
        if overlap(px, py, ps, ps, e[0], e[1], ENEMY_SIZE, ENEMY_SIZE):
            hit = True
            break

    if not hit:
        j = len(g.enemy_bullets) - 1
        while j >= 0:
            b = g.enemy_bullets[j]
            if overlap(px, py, ps, ps, b[0], b[1], ENEMY_BULLET_SIZE, ENEMY_BULLET_SIZE):
                g.enemy_bullets.pop(j)
                hit = True
                break
            j -= 1

    if hit:
        g.lose_life()
        g.invincible = g.INVINCIBLE_FRAMES
        thumby.audio.play(160, 100)
