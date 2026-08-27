"""
Save & Load Persistence System
"""
import os
import json
import config

class SaveSystem:
    def __init__(self, filepath=config.SAVE_FILE):
        self.filepath = filepath

    def save_game(self, player, level_idx, unlocked_levels=None, score=0):
        data = {
            "level_idx": level_idx,
            "score": score,
            "unlocked_levels": unlocked_levels if unlocked_levels else [0],
            "player": {
                "max_hp": player.max_hp,
                "hp": player.hp,
                "max_energy": player.max_energy,
                "shards": player.shards,
                "attack_power": player.attack_power,
                "can_double_jump": player.can_double_jump,
                "dash_unlocked": player.dash_unlocked,
                "shoot_unlocked": player.shoot_unlocked,
            }
        }
        try:
            with open(self.filepath, "w") as f:
                json.dump(data, f, indent=4)
            return True
        except Exception as e:
            print(f"Error saving game: {e}")
            return False

    def load_game(self, player=None):
        if not os.path.exists(self.filepath):
            return None
        try:
            with open(self.filepath, "r") as f:
                data = json.load(f)

            if player and "player" in data:
                pdata = data["player"]
                player.max_hp = pdata.get("max_hp", 100)
                player.hp = pdata.get("hp", player.max_hp)
                player.max_energy = pdata.get("max_energy", 100)
                player.shards = pdata.get("shards", 0)
                player.attack_power = pdata.get("attack_power", 25)
                player.can_double_jump = pdata.get("can_double_jump", True)
                player.dash_unlocked = pdata.get("dash_unlocked", True)
                player.shoot_unlocked = pdata.get("shoot_unlocked", True)

            return data
        except Exception as e:
            print(f"Error loading game: {e}")
            return None
