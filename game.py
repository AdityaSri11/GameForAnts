# shared constants and data, everyone imports this as g
GAME_TITLE = "ANT AIR"

SCREEN_W = 72
SCREEN_H = 40
FPS = 30
PLAYER_SIZE = 5
PLAYER_Y = 33
PLAYER_SPEED = 1
START_LIVES = 3
START_BOMBS = 2
MAX_PLAYER_BULLETS = 12
MAX_ENEMIES = 6
MAX_ENEMY_BULLETS = 6
AUTO_FIRE = True
FIRE_INTERVAL = 8
BULLET_SPEED = 2
ENEMY_SPEED = 1
ENEMY_BULLET_SPEED = 1
INVINCIBLE_FRAMES = 30

# a hit takes points away instead of a life, the score never goes below zero
HIT_COSTS_SCORE = True
HIT_PENALTY = 10

PICKUP_TEST_MODE = False

DOUBLE_SHOT_SECONDS_NORMAL = 15
DOUBLE_SHOT_SECONDS_TEST = 5

if PICKUP_TEST_MODE == True:
    DOUBLE_SHOT_SECONDS = DOUBLE_SHOT_SECONDS_TEST
else:
    DOUBLE_SHOT_SECONDS = DOUBLE_SHOT_SECONDS_NORMAL

TRIPLE_SHOT_SECONDS_NORMAL = 10
TRIPLE_SHOT_SECONDS_TEST = 5

if PICKUP_TEST_MODE == True:
    TRIPLE_SHOT_SECONDS = TRIPLE_SHOT_SECONDS_TEST
else:
    TRIPLE_SHOT_SECONDS = TRIPLE_SHOT_SECONDS_NORMAL

TRIPLE_SHOT_SPREAD = 0.5

BLINK_WARNING_SECONDS = 2

BOSS_DROP_SECONDS_NORMAL = 9
BOSS_DROP_SECONDS_TEST = 4

if PICKUP_TEST_MODE == True:
    BOSS_DROP_SECONDS = BOSS_DROP_SECONDS_TEST
else:
    BOSS_DROP_SECONDS = BOSS_DROP_SECONDS_NORMAL

WEAPON_FRAMES = DOUBLE_SHOT_SECONDS * FPS
TRIPLE_WEAPON_FRAMES = TRIPLE_SHOT_SECONDS * FPS
WEAPON_BLINK_FRAMES = BLINK_WARNING_SECONDS * FPS
BOSS_DROP_FRAMES = BOSS_DROP_SECONDS * FPS

PICKUP_SPEED = 0.5

# player = [x, y]
# player_bullets = [[x, y, dx], ...]
# enemies = [[x, y, type, hp, start_x, speed, wave_speed, wave_amp], ...]
# enemy_bullets = [[x, y], ...]
player = [33, PLAYER_Y]
player_bullets = []
enemies = []
enemy_bullets = []
pickups = []
pickup_index = 0
boss_drop_timer = 0
level_index = 0
weapon_timer = 0
weapon_level = 1
lives = START_LIVES
bombs = START_BOMBS
bomb_flash = 0
audio_lock = 0
score = 0
score_lost = 0
hits_taken = 0
frame = 0
invincible = 0
level_complete = False


def reset_run():
    global lives, bombs, score, score_lost, hits_taken, frame, invincible, bomb_flash, audio_lock
    global pickup_index, weapon_timer, weapon_level, level_index, level_complete
    global boss_drop_timer
    pickup_index = 0
    boss_drop_timer = 0
    level_index = 0
    level_complete = False
    weapon_timer = 0
    weapon_level = 1
    lives = START_LIVES
    bombs = START_BOMBS
    bomb_flash = 0
    audio_lock = 0
    score = 0
    score_lost = 0
    hits_taken = 0
    frame = 0
    invincible = 0
    player[0] = 33
    player[1] = PLAYER_Y
    del player_bullets[:]
    del enemies[:]
    del enemy_bullets[:]
    del pickups[:]
    try:
        import boss
        boss.reset()
    except:
        pass



def lose_life():
    global lives, hits_taken, score, score_lost
    hits_taken += 1
    if HIT_COSTS_SCORE:
        lost = min(HIT_PENALTY, score)
        score -= lost
        score_lost += lost
    else:
        lives -= 1
