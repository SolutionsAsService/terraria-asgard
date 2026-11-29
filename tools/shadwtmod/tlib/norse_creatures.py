"""norse_creatures: sprites for the Asgard mod (see tlib/norse_reg.py for the registry contract)."""
from . import norse, sprites2 as s2

# starting point: the first-pass drawings. Each is replaced by a dedicated Norse drawing.
ENEMIES = {
    "draugr": (s2.enemy_hoplite, 3), "troll": (s2.enemy_cyclops, 3), "jotunn": (s2.enemy_guardian, 3), "odins_raven": (s2.enemy_bird, 4),
    "warg": (norse.enemy_warg, 3), "valkyrie": (norse.enemy_valkyrie, 4), "ratatoskr": (norse.critter_squirrel, 7), "sleipnir": (norse.critter_sleipnir, 7),
}
