"""
Level Blueprint Data for 4 Distinct Worlds
"""

LEVEL_1_OUTPOST = {
    "name": "Level 1: Aether Outpost",
    "theme": "outpost",
    "tile_id": 1,
    "width": 60,
    "height": 20,
    "spawn": (100, 300),
    "exit": (1800, 480),
    "enemies": [
        {"type": "crawler", "pos": (400, 480)},
        {"type": "crawler", "pos": (700, 480)},
        {"type": "sentry", "pos": (950, 320)},
        {"type": "crawler", "pos": (1300, 480)},
    ],
    "shards": [(350, 420), (750, 300), (1200, 350)],
    "shrine": (900, 480),
    "hazards": [(600, 512), (632, 512)]
}

LEVEL_2_CRYSTAL = {
    "name": "Level 2: Crystal Caverns",
    "theme": "crystal",
    "tile_id": 2,
    "width": 60,
    "height": 25,
    "spawn": (100, 600),
    "exit": (1800, 200),
    "enemies": [
        {"type": "drone", "pos": (400, 450)},
        {"type": "drone", "pos": (800, 300)},
        {"type": "sentry", "pos": (1100, 300)},
        {"type": "crawler", "pos": (1400, 500)},
    ],
    "shards": [(400, 380), (850, 250), (1350, 450)],
    "shrine": (1000, 576),
    "hazards": [(500, 736), (532, 736), (564, 736)]
}

LEVEL_3_MOLTEN = {
    "name": "Level 3: Molten Core",
    "theme": "molten",
    "tile_id": 3,
    "width": 65,
    "height": 20,
    "spawn": (100, 300),
    "exit": (1950, 480),
    "enemies": [
        {"type": "crawler", "pos": (350, 480)},
        {"type": "sentry", "pos": (700, 300)},
        {"type": "drone", "pos": (1100, 250)},
        {"type": "sentry", "pos": (1500, 280)},
    ],
    "shards": [(500, 350), (1000, 200), (1550, 220)],
    "shrine": (1200, 480),
    "hazards": [(800, 512), (832, 512), (864, 512), (896, 512)]
}

LEVEL_4_CITADEL = {
    "name": "Level 4: Core Citadel (Boss Arena)",
    "theme": "citadel",
    "tile_id": 4,
    "width": 40,
    "height": 20,
    "spawn": (100, 480),
    "exit": (1100, 480),
    "boss_spawn": (700, 350),
    "enemies": [],
    "shards": [(300, 450), (900, 450)],
    "shrine": (200, 480),
    "hazards": []
}

ALL_LEVELS = [LEVEL_1_OUTPOST, LEVEL_2_CRYSTAL, LEVEL_3_MOLTEN, LEVEL_4_CITADEL]
