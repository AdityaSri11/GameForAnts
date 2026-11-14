import thumby
import math

# enemy bitmaps
standard_enemy_map = bytearray([4, 6, 31, 6, 4])
fast_enemy_map = bytearray([5, 6, 30, 6, 5])
slow_enemy_map = bytearray([14, 31, 21, 31, 14])

enemies = []   # one list for all enemy types

def spawn_standard_enemy(x):
    enemy = thumby.Sprite(5, 5, standard_enemy_map, key=0)
    enemy.type = "standard"
    enemy.start_x = x
    enemy.x = x
    enemy.y = -5
    enemy.speed = .8
    enemy.wave_speed = 0.15
    enemy.wave_amp = 8
    enemies.append(enemy)

def spawn_slow_enemy(x):
    enemy = thumby.Sprite(5, 5, slow_enemy_map, key=0)
    enemy.type = "slow"
    enemy.start_x = x
    enemy.x = x
    enemy.y = -5
    enemy.speed = 0.5
    enemy.wave_speed = 0.08
    enemy.wave_amp = 12
    enemies.append(enemy)

def spawn_fast_enemy(x):
    enemy = thumby.Sprite(5, 5, fast_enemy_map, key=0)
    enemy.type = "fast"
    enemy.start_x = x
    enemy.x = x
    enemy.y = -5
    enemy.speed = 1.2
    enemy.wave_speed = 0.25
    enemy.wave_amp = 5
    enemies.append(enemy)

# Example spawns
spawn_standard_enemy(15)
spawn_slow_enemy(35)
spawn_fast_enemy(55)

thumby.display.setFPS(30)

while True:
    thumby.display.fill(0)

    for enemy in enemies[:]:
        enemy.y += enemy.speed

        offset = int(math.sin(enemy.y * enemy.wave_speed) * enemy.wave_amp)
        enemy.x = enemy.start_x + offset

        if enemy.y > 40:
            enemies.remove(enemy)
        else:
            thumby.display.drawSprite(enemy)

    thumby.display.update()