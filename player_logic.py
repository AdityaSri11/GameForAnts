import thumby
import game as g
import sprites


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
    pass


def draw_player():
    sprites.draw_ship(g.player[0], g.player[1])
