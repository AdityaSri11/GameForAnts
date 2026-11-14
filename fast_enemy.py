import game as g

BITMAP = bytearray([5, 6, 30, 6, 5])
SPEED = 1.2
WAVE_SPEED = 0.25
WAVE_AMP = 5
HP = 1

def spawn(x):
    g.enemies.append([x, -5, "fast", HP, x, SPEED, WAVE_SPEED, WAVE_AMP])