from content.story import SCENES, ENDINGS
from content.npcs import talk
from systems.inventory import show_inventory, use_item
from systems.challenges import terminal_challenge, power_challenge
from security.security import choose, audit
from security.save_load import save_game, load_game
from engine.state import new_state

def attempt_exit(state):
    room = state["location"]
    if room == "Security Office":
        if use_item(state, "Campus ID") and use_item(state, "Keycard"):
            state["ending"] = "Front Exit"
    elif room == "IT Lab":
        if terminal_challenge(state):
            state["ending"] = "System Restored"
    elif room == "Maintenance Room":
        if power_challenge(state):
            state["ending"] = "Service Exit"
    else:
        print("Find an exit in the Security Office, IT Lab or Maintenance Room.")

def play():
    print("CAMPUS LOCKDOWN")
    print("Talk to people, collect items and choose a safe exit.")
    state = new_state()
    audit("GAME_START")
    while not state["ending"]:
        print("\n" + state["location"] + ": " + SCENES[state["location"]])
        action = choose(["Move", "Talk to NPC", "View inventory", "Attempt exit", "Save", "Load", "Quit"])
        if action == 1:
            rooms = list(SCENES)
            state["location"] = rooms[choose(rooms) - 1]
            audit("CHOICE_MADE", state["location"])
        elif action == 2:
            talk(state)
        elif action == 3:
            show_inventory(state)
        elif action == 4:
            attempt_exit(state)
        elif action == 5:
            save_game(state)
        elif action == 6:
            loaded = load_game()
            if loaded is not None:
                state = loaded
        else:
            audit("GAME_END", "Quit")
            return
    print("\nENDING:", state["ending"])
    print(ENDINGS[state["ending"]])
    audit("GAME_END", state["ending"])
