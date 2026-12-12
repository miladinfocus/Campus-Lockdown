from engine.game_engine import play
from security.security import audit

if __name__ == "__main__":
    try:
        play()
    except (EOFError, KeyboardInterrupt):
        print("\nGame closed.")
        audit("GAME_END", "Interrupted")
