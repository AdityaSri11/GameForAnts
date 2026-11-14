import game as g

BITMAP = bytearray([4, 6, 31, 6, 4])
SPEED = 0.8
WAVE_SPEED = 0.15
WAVE_AMP = 8
HP = 1

def spawn(x):
    g.enemies.append([x, -5, "standard", HP, x, SPEED, WAVE_SPEED, WAVE_AMP])