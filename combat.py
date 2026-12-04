import thumby
import game as g

#for bomb flash
BOMB_FLASH_FRAMES = 5

def use_bomb():
    if g.bombs <= 0:
        return
    g.bombs -= 1
    del g.enemies[:]
    del g.enemy_bullets[:]
    # Boss Damage
    try:
        import boss
        if boss.is_active():
            boss.health = max(0, boss.health - 10)
    except:
        pass
    g.bomb_flash = BOMB_FLASH_FRAMES
    g.audio_lock = 8
    thumby.audio.play(280, 120)


def update_bomb_flash():
    if g.bomb_flash > 0:
        g.bomb_flash -= 1
    if g.audio_lock > 0:
        g.audio_lock -= 1

#for the bomb flash effect
def apply_invert():
    if g.bomb_flash > 0:
        buf = thumby.display.display.buffer
        for i in range(len(buf)):
            buf[i] ^= 0xFF

def draw_hud():
    thumby.display.drawText(str(g.hits_taken), 0, 0, 1)
    bomb_text = "B=" + str(g.bombs)
    x = g.SCREEN_W - (len(bomb_text) * 6 - 1)
    thumby.display.drawText(bomb_text, x, 0, 1)