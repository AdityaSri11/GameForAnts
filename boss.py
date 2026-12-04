# Code inspired from https://thumby.us/Education/Get-Started/

# from thumbySprite import Sprite
# import thumbyButton as buttons
# from thumbyGraphics import display

import thumby
import random
import game as g
import math

# shipMap = # BITMAP: width: 13, height: 13

bitmap6 = bytearray([8, 4, 2, 1, 1, 2, 4, 14, 115, 127, 191, 190, 190, 191, 127, 115, 14, 4, 2, 1, 1, 2, 4, 8])

# BITMAP: width: 4, height: 4
# BITMAP: width: 4, height: 4
bitmap3 = bytearray([9, 6, 6, 9])

ant1 = thumby.Sprite(24, 8, bitmap6, key=0)
# Need to move to start routine
# ant1.x = 0
# ant1.y = 7

ant2 = thumby.Sprite(24, 8, bitmap6, key=0)
# ant2.x = 24
# ant2.y = 7

ant3 = thumby.Sprite(24, 8, bitmap6, key=0)
# ant3.x = 48
# ant3.y = 7

bitmap0 = bytearray([3])

antler_shots = [thumby.Sprite(1, 2, bitmap0) for _ in range(6)]
mouth_shots = [thumby.Sprite(4, 4, bitmap3) for _ in range(3)]

active = False
dropping = False
antler_a = 0
antler_c = 0
mouth_b = 0
antler_start_x = [0, 0]
mouth_start_x = 0
volley_hit = False

# Health is a percent of the total health
health = 300

def reset():
    global active, health, dropping
    active = False
    health = 300
    dropping = False
    for s in antler_shots:
        s.y = 10
    for s in mouth_shots:
        s.y = 14


# start that will be called by level.py
def start():
    global active, health, dropping
    if active:
        return
    active = True
    health = 300
    dropping = False

    # Boss positioning
    ant1.x = 0;
    ant1.y = 7
    ant2.x = 24;
    ant2.y = 7
    ant3.x = 48;
    ant3.y = 7

    x_s = [0, 24, 24, 48, 48, 71]
    for i, s in enumerate(antler_shots):
        s.x = x_s[i]
        s.y = 10

    x_m = [10, 34, 58]
    for i, s in enumerate(mouth_shots):
        s.x = x_m[i]
        s.y = 14

    # Sound when boss spawns
    thumby.audio.play(220, 80)
    thumby.audio.play(277, 80)
    thumby.audio.play(330, 120)


def update():
    # need to remove display calls
    global dropping, antler_a, antler_c, mouth_b, health, active, antler_start_x, mouth_start_x, volley_hit
    if not active:
        return

    if not dropping:
        antler_a = random.randint(0, 5)
        antler_c = random.randint(0, 5)
        while antler_a == antler_c:
            antler_a = random.randint(0, 5)
            antler_c = random.randint(0, 5)
        mouth_b = random.randint(0, 2)
        dropping = True
        volley_hit = False
        antler_start_x[0] = antler_shots[antler_a].x
        antler_start_x[1] = antler_shots[antler_c].x
        mouth_start_x = mouth_shots[mouth_b].x

    # Enemy fire weaves back and forth
    for idx, s in enumerate((antler_shots[antler_a], antler_shots[antler_c])):
        s.y += 0.8
        offset = int(math.sin(s.y * 0.25) * 6)
        s.x = antler_start_x[idx] + offset

    s = mouth_shots[mouth_b]
    s.y += 1.3
    offset = int(math.sin(s.y * 0.2) * 8)
    s.x = mouth_start_x + offset

    if antler_shots[antler_a].y > 40:
        dropping = False
        antler_shots[antler_a].y = 10
        antler_shots[antler_c].y = 10
        mouth_shots[mouth_b].y = 14

    # need to add collision detection here
    if dropping and not volley_hit and g.invincible <= 0:
        px, py, ps = g.player[0], g.player[1], g.PLAYER_SIZE
        for s in (antler_shots[antler_a], antler_shots[antler_c]):
            if px < s.x + 1 and s.x < px + ps and py < s.y + 2 and s.y < py + ps:
                g.lose_life()
                g.invincible = g.INVINCIBLE_FRAMES
                volley_hit = True
                break
        if g.invincible <= 0:
            s = mouth_shots[mouth_b]
            if px < s.x + 4 and s.x < px + ps and py < s.y + 4 and s.y < py + ps:
                g.lose_life()
                g.invincible = g.INVINCIBLE_FRAMES
                volley_hit = True

    i = len(g.player_bullets) - 1
    while i >= 0:
        b = g.player_bullets[i]
        if 0 <= b[0] <= 72 and 7 <= b[1] <= 18:
            health -= 2
            g.player_bullets.pop(i)
        i -= 1

    if health <= 0:
        health = 0
        # Boss defeated
        global active
        active = False
        g.score += 200
        g.level_complete = True
        thumby.audio.play(523, 150)
        thumby.audio.play(659, 200)


def draw():
    if not active:
        return

    # health bar
    thumby.display.drawRectangle(26, 0, 24, 6, 1)
    thumby.display.drawFilledRectangle(28, 2, int((20 * max(0, health)) / 300), 2, 1)

    # sprite call outs
    thumby.display.drawSprite(ant1)
    thumby.display.drawSprite(ant2)
    thumby.display.drawSprite(ant3)

    if dropping:
        thumby.display.drawSprite(antler_shots[antler_a])
        thumby.display.drawSprite(antler_shots[antler_c])
        thumby.display.drawSprite(mouth_shots[mouth_b])


def clear_shots():
    global dropping
    dropping = False
    for s in antler_shots:
        s.y = 10
    for s in mouth_shots:
        s.y = 14

def is_active():
    return active