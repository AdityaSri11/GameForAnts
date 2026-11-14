import thumby

START_SONG = [
    (220, 60),   # A3
    (220, 60),   # A3
    (330, 60),   # E4
    (440, 60),   # A4
    (415, 60),   # G#4
    (330, 60),   # E4
    (294, 120),  # D4
    (0, 60),     # rest
    (247, 60),   # B3
    (294, 60),   # D4
    (370, 60),   # F#4
    (440, 140),  # A4
    (0, 80),     # rest

    (330, 60),   # E4
    (440, 60),   # A4
    (523, 60),   # C5
    (494, 60),   # B4
    (440, 60),   # A4
    (370, 60),   # F#4
    (330, 120),  # E4
    (0, 60),     # rest
    (523, 60),   # C5
    (494, 60),   # B4
    (440, 60),   # A4
    (415, 60),   # G#4
    (330, 120),  # E4
    (0, 80),     # rest

    (220, 60),   # A3
    (262, 60),   # C4
    (294, 60),   # D4
    (330, 60),   # E4
    (349, 60),   # F4
    (330, 60),   # E4
    (294, 60),   # D4
    (247, 60),   # B3
    (220, 120),  # A3
    (0, 60),     # rest
    (440, 60),   # A4
    (330, 60),   # E4
    (220, 140),  # A3
    (0, 80),     # rest

    (659, 120),  # E5
    (622, 100),  # D#5
    (587, 100),  # D5
    (523, 140),  # C5
    (0, 60),     # rest
    (440, 120),  # A4
    (415, 140),  # G#4
    (330, 160),  # E4
    (220, 260),  # A3
    (0, 140),    # rest
]

_index = 0
_timer = 0


def update():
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
    global _index, _timer
    thumby.audio.stop()
    _index = 0
    _timer = 0