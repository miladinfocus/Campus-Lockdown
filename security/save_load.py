import json
import hashlib
from security.security import audit
from content.story import SCENES
from systems.inventory import ITEMS

def checksum(state):
    data = json.dumps(state, sort_keys=True)
    return hashlib.sha256(data.encode()).hexdigest()

def save_game(state):
    try:
        with open("savegame.json", "w") as file:
            json.dump({"state": state, "hash": checksum(state)}, file, indent=2)
        print("Game saved.")
        audit("SAVE_ATTEMPT", "SUCCESS")
    except OSError:
        print("Save failed.")
        audit("SAVE_ATTEMPT", "FAIL")

def load_game():
    try:
        with open("savegame.json") as file:
            saved = json.load(file)
        state = saved["state"]
        if checksum(state) != saved["hash"]:
            raise ValueError("Save tampered")
        if state["location"] not in SCENES or state["ending"] != "":
            raise ValueError("Invalid state")
        if not isinstance(state["inventory"], list) or any(item not in ITEMS for item in state["inventory"]):
            raise ValueError("Invalid inventory")
        audit("LOAD_ATTEMPT", "SUCCESS")
        print("Game loaded.")
        return state
    except (OSError, ValueError, KeyError, TypeError):
        print("Save missing, damaged or tampered with.")
        audit("LOAD_ATTEMPT", "FAIL")
        return None
