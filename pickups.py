import thumby
import random
import game as g
import boss
from collisions import overlap


PICKUP_SIZE = 5

WEAPON_PICTURE = bytearray([31, 17, 21, 17, 31])
BOMB_PICTURE = bytearray([14, 17, 17, 17, 14])
TRIPLE_PICTURE = bytearray([15, 8, 31, 8, 15])

X = 0
Y = 1
KIND = 2


NORMAL_SCHEDULE = [
    (6, "weapon", 33),
    (12, "bomb", 15),
    (18, "weapon", 50),
    (25, "triple", 33),
    (32, "bomb", 55),
    (38, "weapon", 20),
    (45, "bomb", 40),
    (50, "weapon", 30),
    (58, "triple", 33),
]

TEST_SCHEDULE = [
    (2, "weapon", 33),
    (5, "bomb", 20),
    (10, "weapon", 50),
    (14, "triple", 33),
]

if g.PICKUP_TEST_MODE == True:
    SCHEDULE = TEST_SCHEDULE
else:
    SCHEDULE = NORMAL_SCHEDULE


def spawn_pickup(x, kind):
    start_y = -PICKUP_SIZE
    new_pickup = [x, start_y, kind]
    g.pickups.append(new_pickup)


def spawn_pickups_that_are_due():
    while g.pickup_index < len(SCHEDULE):
        next_entry = SCHEDULE[g.pickup_index]
        seconds = next_entry[0]
        kind = next_entry[1]
        x = next_entry[2]

        frame_to_spawn = seconds * g.FPS

        if g.frame < frame_to_spawn:
            break

        spawn_pickup(x, kind)
        g.pickup_index = g.pickup_index + 1


def spawn_boss_drop_if_due():
    if not boss.is_active():
        return

    g.boss_drop_timer = g.boss_drop_timer + 1
    if g.boss_drop_timer < g.BOSS_DROP_FRAMES:
        return

    g.boss_drop_timer = 0
    x = random.randint(4, g.SCREEN_W - PICKUP_SIZE - 4)

    roll = random.randint(1, 10)
    if roll <= 6:
        kind = "weapon"
    elif roll <= 9:
        kind = "bomb"
    else:
        kind = "triple"

    spawn_pickup(x, kind)


def collect_pickup(kind):
    if kind == "weapon":
        if g.weapon_level < 3:
            g.weapon_level = 2
        if g.weapon_timer < g.WEAPON_FRAMES:
            g.weapon_timer = g.WEAPON_FRAMES

    if kind == "triple":
        g.weapon_level = 3
        g.weapon_timer = g.TRIPLE_WEAPON_FRAMES

    if kind == "bomb":
        g.bombs = g.bombs + 1

    if g.audio_lock <= 0:
        thumby.audio.play(2400, 60)


def player_is_touching(pickup):
    player_x = g.player[0]
    player_y = g.player[1]
    player_size = g.PLAYER_SIZE

    pickup_x = pickup[X]
    pickup_y = pickup[Y]

    touching = overlap(player_x, player_y, player_size, player_size,
                       pickup_x, pickup_y, PICKUP_SIZE, PICKUP_SIZE)
    return touching


def update():
    spawn_pickups_that_are_due()
    spawn_boss_drop_if_due()

    pickups_to_keep = []

    for pickup in g.pickups:
        pickup[Y] = pickup[Y] + g.PICKUP_SPEED

        if player_is_touching(pickup):
            collect_pickup(pickup[KIND])
            continue

        if pickup[Y] > g.SCREEN_H:
            continue

        pickups_to_keep.append(pickup)

    g.pickups[:] = pickups_to_keep


def draw():
    frame_in_blink_cycle = g.frame % 8
    if frame_in_blink_cycle < 2:
        return

    for pickup in g.pickups:
        if pickup[KIND] == "weapon":
            picture = WEAPON_PICTURE
        elif pickup[KIND] == "triple":
            picture = TRIPLE_PICTURE
        else:
            picture = BOMB_PICTURE

        draw_x = int(pickup[X])
        draw_y = int(pickup[Y])

        sprite = thumby.Sprite(PICKUP_SIZE, PICKUP_SIZE, picture, draw_x, draw_y, key=0)
        thumby.display.drawSprite(sprite)
