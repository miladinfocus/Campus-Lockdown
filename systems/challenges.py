from security.security import choose, audit
from systems.inventory import use_item

def terminal_challenge(state):
    if not use_item(state, "Code Note"):
        audit("CHALLENGE_ATTEMPT", "Terminal FAIL - missing note")
        return False
    answer = choose(["1234", "2468", "0000"])
    success = answer == 2
    audit("CHALLENGE_ATTEMPT", "Terminal " + ("SUCCESS" if success else "FAIL"))
    print("Controller restored." if success else "Incorrect code. Try again.")
    return success

def power_challenge(state):
    if not use_item(state, "Fuse") or not use_item(state, "Flashlight"):
        audit("CHALLENGE_ATTEMPT", "Power FAIL - missing items")
        return False
    print("The simulated panel says: select the green indicator.")
    success = choose(["Red", "Green", "Blue"]) == 2
    audit("CHALLENGE_ATTEMPT", "Power " + ("SUCCESS" if success else "FAIL"))
    print("Power restored." if success else "Wrong indicator. Try again.")
    return success
