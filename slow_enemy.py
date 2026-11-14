import game as g

BITMAP = bytearray([14, 31, 21, 31, 14])
SPEED = 0.5
WAVE_SPEED = 0.08
WAVE_AMP = 12
HP = 2

def spawn(x):
    g.enemies.append([x, -5, "slow", HP, x, SPEED, WAVE_SPEED, WAVE_AMP])