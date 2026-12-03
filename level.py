import game as g
import standard_enemy
import fast_enemy
import slow_enemy
import pickups
import boss

# Schedule: (seconds, kind, x)
# kind can be "standard", "fast", "slow", "weapon", "triple", "bomb", "boss"
# Times are in seconds from the start of the run (based on g.frame / FPS)

LEVEL_SCHEDULE = [
    # Wave 1
    (1.0, "standard", 20),
    (1.5, "standard", 50),
    (2.0, "fast", 35),
    (4.0, "slow", 15),
    (4.5, "slow", 55),
    (5.0, "fast", 10),
    (5.5, "fast", 60),

    # Wave 2
    (8.0, "slow", 15),
    (8.1, "standard", 50),
    (8.2, "fast", 40),
    (8.3, "fast", 45),
    (8.3, "standard", 33),
    (9.0, "slow", 15),
    (9.1, "standard", 25),
    (9.2, "fast", 20),
    (9.3, "fast", 30),
    (9.3, "standard", 33),

    # Wave 3
    (11.0, "standard", 15),
    (11.1, "standard", 50),
    (11.2, "fast", 20),
    (11.3, "standard", 45),
    (12.3, "standard", 33),
    (13.0, "slow", 10),
    (13.1, "standard", 15),
    (14.2, "slow", 20),
    (14.3, "slow", 30),
    (14.3, "fast", 33),

    # Wave 4
    (16.0, "standard", 15),
    (16.1, "standard", 15),
    (16.2, "fast", 15),
    (17.3, "slow", 25),
    (18.3, "slow", 33),
    (19.0, "slow", 50),
    (19.1, "standard", 10),
    (19.2, "slow", 23),
    (19.3, "slow", 25),
    (19.3, "fast", 33),
    (20.0, "standard", 12),
    (20.1, "standard", 17),
    (20.2, "fast", 25),
    (21.3, "standard", 32),
    (21.3, "standard", 17),
    (22.0, "slow", 15),
    (22.1, "standard", 40),
    (23.2, "slow", 45),
    (23.3, "slow", 25),
    (23.3, "fast", 33),

    # Wave 5
    (26.0, "fast", 15),
    (26.1, "standard", 15),
    (26.2, "fast", 15),
    (26.5, "slow", 25),
    (26.6, "fast", 33),
    (27.0, "fast", 50),
    (27.2, "standard", 10),
    (27.4, "slow", 23),
    (27.4, "slow", 35),
    (27.7, "fast", 33),
    (28.0, "fast", 12),
    (28.1, "standard", 17),
    (28.2, "fast", 25),
    (28.3, "fast", 32),
    (28.9, "standard", 17),
    (29.1, "slow", 15),
    (29.3, "fast", 40),
    (29.7, "fast", 45),
    (29.8, "slow", 25),
    (30.0, "fast", 33),

    # Wave 6
    (32.0, "fast", 15),
    (33.1, "standard", 25),
    (33.2, "fast", 20),
    (34.5, "slow", 35),
    (34.9, "fast", 30),
    (36.0, "fast", 45),
    (36.5, "standard", 10),
    (37.0, "slow", 20),

    # Wave 7
    (38.0, "fast", 20),
    (38.1, "fast", 25),
    (38.8, "fast", 30),
    (39.0, "slow", 5),
    (39.2, "fast", 50),
    (39.5, "fast", 33),
    (39.7, "standard", 30),
    (39.7, "slow", 27),
    (40.0, "slow", 45),
    (40.2, "fast", 43),
    (40.5, "slow", 12),
    (41.0, "standard", 10),
    (41.2, "fast", 5),
    (41.4, "fast", 15),
    (42.0, "standard", 7),
    (42.2, "slow", 35),
    (42.7, "slow", 32),
    (42.9, "fast", 40),
    (43.7, "slow", 55),
    (44.0, "fast", 30),

    # Wave 8
    (45.0, "fast", 15),
    (45.0, "standard", 15),
    (45.3, "fast", 15),
    (45.5, "slow", 25),
    (45.5, "fast", 33),
    (46.0, "fast", 50),
    (46.5, "standard", 10),
    (46.8, "slow", 23),
    (47.0, "slow", 25),
    (47.0, "fast", 33),
    (47.3, "fast", 12),
    (47.5, "standard", 17),
    (47.9, "fast", 25),
    (48.2, "fast", 32),
    (48.2, "standard", 17),
    (48.5, "slow", 15),
    (49.0, "fast", 40),
    (49.0, "fast", 45),
    (49.3, "slow", 25),
    (50.0, "fast", 33),
    (50.0, "fast", 15),
    (50.4, "standard", 15),
    (50.8, "fast", 15),
    (51.4, "slow", 25),
    (51.6, "fast", 33),
    (51.9, "fast", 50),
    (52.6, "standard", 10),
    (52.9, "slow", 23),
    (53.0, "slow", 25),
    (53.5, "fast", 33),
    (54.5, "fast", 12),
    (55.0, "standard", 17),
    (55.3, "fast", 25),
    (55.5, "fast", 32),
    (56.0, "standard", 17),
    (56.5, "slow", 15),
    (57.5, "fast", 40),
    (58.0, "fast", 45),
    (59.0, "slow", 25),
    (60.0, "fast", 33),

    # The Boss!
    (62.0, "boss", 0),
]


def update():
    while g.level_index < len(LEVEL_SCHEDULE):
        entry = LEVEL_SCHEDULE[g.level_index]
        seconds = entry[0]
        kind = entry[1]
        x = entry[2]

        frame_to_spawn = int(seconds * g.FPS)

        if g.frame < frame_to_spawn:
            break

        if kind == "standard":
            standard_enemy.spawn(x)
        elif kind == "fast":
            fast_enemy.spawn(x)
        elif kind == "slow":
            slow_enemy.spawn(x)
        elif kind == "weapon" or kind == "triple" or kind == "bomb":
            pickups.spawn_pickup(x, kind)
        elif kind == "boss":
            boss.start()

        g.level_index += 1
