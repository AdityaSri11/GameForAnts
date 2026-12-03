import thumby
import game as g
import sprites


def draw_start_screen(tick):
    thumby.display.drawText(g.GAME_TITLE, 15, 3, 1)
    thumby.display.drawText(g.GAME_TITLE, 16, 3, 1)
    sprites.draw_ship(3, 3)
    sprites.draw_ship(64, 3)
    thumby.display.drawLine(0, 12, 71, 12, 1)
    thumby.display.drawText("START", 21, 22, 1)
    if (tick // 10) % 2 == 0:
        thumby.display.drawText(">", 12, 22, 1)


def draw_end_screen(can_restart):
    thumby.display.drawText("GAME OVER", 10, 3, 1)
    sprites.draw_ship(1, 4)
    sprites.draw_ship(66, 4)
    thumby.display.drawLine(0, 12, 71, 12, 1)

    # centered score, 6 pixels per character minus the last gap
    score_text = "SCORE " + str(g.score)
    x = (g.SCREEN_W - (len(score_text) * 6 - 1)) // 2
    thumby.display.drawText(score_text, x, 15, 1)

    hits_text = "HITS " + str(g.hits_taken)
    x = (g.SCREEN_W - (len(hits_text) * 6 - 1)) // 2
    thumby.display.drawText(hits_text, x, 23, 1)

    # restart hint appears after the short lockout, 12 characters fit in 71 pixels
    if can_restart:
        thumby.display.drawText("A TO RESTART", 0, 32, 1)
