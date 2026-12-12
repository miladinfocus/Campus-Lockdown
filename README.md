# Campus Lockdown
CYSE 130 final project prototype. Repository owner: miladinfocus. AI-assisted implementation.

## Run
Install Python 3, open a terminal in this folder and run `python3 main.py`. Use numbered choices. No third-party packages are needed.

## Story paths and endings
- Front exit: collect campus ID and keycard, then leave with the guard.
- System restored: collect the code note and reset the simulated controller.
- Service exit: collect flashlight and fuse, then restore the simulated panel.

## Locations, NPCs and items
| Location | NPC | Item and use |
|---|---|---|
| Lobby | Alex | Flashlight for service exit |
| Library | Mia | Code Note for controller puzzle |
| Security Office | Officer Lee | Keycard for front exit |
| IT Lab | Jordan | Campus ID for front exit |
| Maintenance Room | Sam | Fuse for panel puzzle |

## Challenges
- IT Lab: select the correct reset code (2468). Success restores the system; failure lets you retry.
- Maintenance Room: use the fuse and flashlight, then select the green indicator. Success opens the service exit; failure lets you retry.

## Cyber Pack
- Input validation: numbered menus repeat on invalid numbers or text.
- Audit logging: audit_log.txt records timestamps, game starts/ends, moves, invalid input, save/load and challenge results.
- Save/load: savegame.json stores the game state and its SHA-256 checksum. Loading recomputes the checksum and rejects changed or malformed saves. This detects accidental or simple edits, not an attacker who recomputes the checksum.

Inventory, save and load are available from every location. See docs/flowchart.svg for story branches.
