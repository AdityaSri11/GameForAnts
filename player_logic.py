import thumby
import game as g
import sprites

BULLET_SIZE = 2

DOUBLE_SHOT_GAP = 2


def update_player():
    if thumby.buttonL.pressed():
        g.player[0] -= g.PLAYER_SPEED
    if thumby.buttonR.pressed():
        g.player[0] += g.PLAYER_SPEED
    if g.player[0] < 0:
        g.player[0] = 0
    if g.player[0] > g.SCREEN_W - g.PLAYER_SIZE:
        g.player[0] = g.SCREEN_W - g.PLAYER_SIZE


def double_shot_is_on():
    if g.weapon_timer > 0:
        return True
    else:
        return False


def double_shot_is_about_to_end():
    if g.weapon_timer > 0 and g.weapon_timer <= g.WEAPON_BLINK_FRAMES:
        return True
    else:
        return False


def count_down_weapon_timer():
    if g.weapon_timer > 0:
        g.weapon_timer = g.weapon_timer - 1
        if g.weapon_timer == 0:
            g.weapon_level = 1


def fire():
    center_x = g.player[0] + (g.PLAYER_SIZE - BULLET_SIZE) // 2
    bullet_y = g.player[1] - BULLET_SIZE

    if double_shot_is_on() and g.weapon_level == 3:
        left_bullet_x = center_x - DOUBLE_SHOT_GAP
        right_bullet_x = center_x + DOUBLE_SHOT_GAP
        bullet_x_positions = [center_x, left_bullet_x, right_bullet_x]
        bullet_x_speeds = [0, -g.TRIPLE_SHOT_SPREAD, g.TRIPLE_SHOT_SPREAD]
    elif double_shot_is_on():
        left_bullet_x = center_x - DOUBLE_SHOT_GAP
        right_bullet_x = center_x + DOUBLE_SHOT_GAP
        bullet_x_positions = [left_bullet_x, right_bullet_x]
        bullet_x_speeds = [0, 0]
    else:
        bullet_x_positions = [center_x]
        bullet_x_speeds = [0]

    bullets_on_screen = len(g.player_bullets)
    bullets_in_this_shot = len(bullet_x_positions)
    if bullets_on_screen + bullets_in_this_shot > g.MAX_PLAYER_BULLETS:
        return

    for n in range(bullets_in_this_shot):
        new_bullet = [bullet_x_positions[n], bullet_y, bullet_x_speeds[n]]
        g.player_bullets.append(new_bullet)

    if g.audio_lock <= 0:
        thumby.audio.play(1800, 35)


def update_player_bullets():
    count_down_weapon_timer()

    i = len(g.player_bullets) - 1
    while i >= 0:
        b = g.player_bullets[i]
        b[0] = b[0] + b[2]
        b[1] -= g.BULLET_SPEED
        off_top = b[1] + BULLET_SIZE <= 0
        off_side = b[0] + BULLET_SIZE <= 0 or b[0] >= g.SCREEN_W
        if off_top or off_side:
            g.player_bullets.pop(i)
        i -= 1

    if g.AUTO_FIRE and g.frame % g.FIRE_INTERVAL == 0:
        fire()


def draw_player():
    # blink while invincible after a hit
    if g.invincible == 0 or g.frame % 4 < 2:
        sprites.draw_ship(g.player[0], g.player[1])

    if double_shot_is_about_to_end():
        frame_in_blink_cycle = g.frame % 6
        if frame_in_blink_cycle < 3:
            return

    for b in g.player_bullets:
        thumby.display.drawFilledRectangle(int(b[0]), int(b[1]), BULLET_SIZE, BULLET_SIZE, 1)
