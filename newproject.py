import thumby
import sys

sys.path.append('/Games/newproject')

import game as g
import sprites
import screens
import player_logic
import enemy_logic
import combat
import collisions
import random
import standard_enemy
import fast_enemy
import slow_enemy
import start_song
import pickups
import level
import boss

STATE_START = 0
STATE_PLAY = 1
STATE_END = 2
state = STATE_START
menu_tick = 0
bg_offset = 0
a_prev = False
b_prev = False

# A is ignored for the first 1.5 seconds of the end screen so a stray tap can't wipe the score
END_LOCK_FRAMES = 45
end_lock = 0

thumby.display.setFPS(g.FPS)

while True:
    thumby.display.fill(0)

    # new press = pressed now and not pressed last frame
    a_now = thumby.buttonA.pressed()
    b_now = thumby.buttonB.pressed()
    a_hit = a_now and not a_prev
    b_hit = b_now and not b_prev
    a_prev = a_now
    b_prev = b_now

    if state == STATE_START:
        menu_tick += 1
        start_song.update()

        if menu_tick % 2 == 0:
            bg_offset = (bg_offset + 1) % g.SCREEN_H
        sprites.draw_background(bg_offset)
        screens.draw_start_screen(menu_tick)
        if a_hit:
            start_song.stop()
            g.reset_run()
            bg_offset = 0
            state = STATE_PLAY

    elif state == STATE_PLAY:
        g.frame += 1
        if g.frame % 2 == 0:
            bg_offset = (bg_offset + 1) % g.SCREEN_H

        combat.update_bomb_flash()

        if b_hit:
            combat.use_bomb()

        # temp test enemies, remove when enemy_logic has real enemies
        #if g.frame % 50 == 0 and len(g.enemies) < g.MAX_ENEMIES:
        #    x = random.randint(4, 62)
        #    choice = random.randint(0, 2)
        #    if choice == 0:
        #        standard_enemy.spawn(x)
        #    elif choice == 1:
        #        fast_enemy.spawn(x)
        #    else:
        #        slow_enemy.spawn(x)

        # import level design from level
        level.update()

        # Boss updates when activated
        boss.update()


        player_logic.update_player()
        player_logic.update_player_bullets()
        pickups.update()
        enemy_logic.update_enemies()
        enemy_logic.update_enemy_bullets()
        collisions.check_collisions()

        if g.lives <= 0 or g.level_complete:
            end_lock = END_LOCK_FRAMES
            state = STATE_END

        sprites.draw_background(bg_offset)
        enemy_logic.draw_enemies()
        pickups.draw()
        boss.draw()
        player_logic.draw_player()
        combat.draw_hud()

    else:
        menu_tick += 1
        if end_lock > 0:
            end_lock -= 1
        if menu_tick % 2 == 0:
            bg_offset = (bg_offset + 1) % g.SCREEN_H
        sprites.draw_background(bg_offset)
        screens.draw_end_screen(end_lock == 0)
        if a_hit and end_lock == 0:
            g.reset_run()
            bg_offset = 0
            state = STATE_PLAY

    combat.apply_invert()
    thumby.display.update()
