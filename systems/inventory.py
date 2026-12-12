ITEMS = ["Campus ID", "Code Note", "Keycard", "Fuse", "Flashlight"]

def add_item(state, item):
    if item not in state["inventory"]:
        state["inventory"].append(item)
        print("Collected:", item)

def show_inventory(state):
    print("Inventory:", ", ".join(state["inventory"]) or "Empty")

def use_item(state, item):
    if item in state["inventory"]:
        print("Used:", item)
        return True
    print("You need:", item)
    return False
