import thumby

# Simple looping chiptune for the start screen
# (frequency Hz, duration ms)
START_SONG = [
    (294, 280),  # D4
    (349, 280),  # F4
    (392, 200),  # G4
    (440, 200),  # A4
    (392, 240),  # G4
    (349, 320),  # F4

    # Rising tension
    (330, 200),  # E4
    (349, 200),  # F4
    (392, 180),  # G4
    (440, 180),  # A4
    (494, 160),  # B4
    (523, 400),  # C5 (held peak)

    # Ominous descent
    (494, 220),  # B4
    (440, 220),  # A4
    (392, 240),  # G4
    (349, 280),  # F4
    (330, 320),  # E4
    (294, 480),  # D4 (low landing)

    (0, 200),    # rest before loop
]

_index = 0
_timer = 0


def update():
    """Call every frame while on the start screen."""
    global _index, _timer

    if _timer <= 0:
        freq, dur = START_SONG[_index]
        if freq > 0:
            thumby.audio.play(freq, dur)
        _timer = dur
        _index = (_index + 1) % len(START_SONG)
    else:
        _timer -= 33   # ~1 frame at 30 FPS


def stop():
    """Stop the song and reset so it starts fresh next time."""
    global _index, _timer
    thumby.audio.stop()
    _index = 0
    _timer = 0