from systems.inventory import add_item
from security.security import choose

NPCS = {
    "Lobby": ("Alex", "Take my spare flashlight for the service hallway.", "Flashlight"),
    "Library": ("Mia", "Here is the authorized reset code: 2468.", "Code Note"),
    "Security Office": ("Officer Lee", "Show your campus ID at the front exit.", "Keycard"),
    "IT Lab": ("Jordan", "I found your campus ID. You can use it at security.", "Campus ID"),
    "Maintenance Room": ("Sam", "Take this replacement fuse for our training panel.", "Fuse")
}

def talk(state):
    name, dialogue, item = NPCS[state["location"]]
    print(name + ": " + dialogue)
    if choose(["Accept item", "Decline"]) == 1:
        add_item(state, item)
