import thumby
import game as g
import sprites

BULLET_SIZE = 2


def update_player():
    if thumby.buttonL.pressed():
        g.player[0] -= g.PLAYER_SPEED
    if thumby.buttonR.pressed():
        g.player[0] += g.PLAYER_SPEED
    if g.player[0] < 0:
        g.player[0] = 0
    if g.player[0] > g.SCREEN_W - g.PLAYER_SIZE:
        g.player[0] = g.SCREEN_W - g.PLAYER_SIZE


def update_player_bullets():
    i = len(g.player_bullets) - 1
    while i >= 0:
        b = g.player_bullets[i]
        b[1] -= g.BULLET_SPEED
        if b[1] + BULLET_SIZE <= 0:
            g.player_bullets.pop(i)
        i -= 1

    if g.AUTO_FIRE and g.frame % g.FIRE_INTERVAL == 0:
        if len(g.player_bullets) < g.MAX_PLAYER_BULLETS:
            x = g.player[0] + (g.PLAYER_SIZE - BULLET_SIZE) // 2
            y = g.player[1] - BULLET_SIZE
            g.player_bullets.append([x, y])
            if g.audio_lock <= 0:
                thumby.audio.play(1800, 35)


def draw_player():
    # blink while invincible after a hit
    if g.invincible == 0 or g.frame % 4 < 2:
        sprites.draw_ship(g.player[0], g.player[1])
    for b in g.player_bullets:
        thumby.display.drawFilledRectangle(b[0], b[1], BULLET_SIZE, BULLET_SIZE, 1)