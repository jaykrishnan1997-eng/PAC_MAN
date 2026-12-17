# Engine and interface agreement

Proposed for the kickoff. Record the team's final choices and later changes in [decisions.md](decisions.md).

## Agree on a boundary before coding

| Boundary | Producer | Consumer | Agreement |
|---|---|---|---|
| CLI and configuration | CLI task | App task | The entry point validates one JSON path and passes a session and writable score path to `run(session, score_path)`. |
| Keyboard and elapsed time | Input task | Session task | `session.step(actions, dt_seconds)` receives an ordered sequence and elapsed seconds once per frame. |
| Read-only state | Session task | Rendering task | `session.snapshot()` provides the current state without any graphics objects. UI code never mutates the maze or score. |
| Name and ranking | Name screen | Score store | The store accepts the final integer score and a validated name, once per finished game. |
| Build dependencies | Package task | Setup task | The packaging task edits the build script or spec. Coordinate edits to Makefile and dependency files before changing them. |

The app owns menu navigation and text input. A session owns all movement, time, collisions, consumables, score, lives, ghost modes, cheats and level changes. Inject a fake session to test screens, or feed actions to a real session without opening a window. The PM-01 claimant writes the initial Python contract. Agree on field changes together and update fixtures in the same PR.

## Suggested actions and states

- **Actions** · `START`, `UP`, `RIGHT`, `DOWN`, `LEFT`, `PAUSE`, `RESUME`, `MENU`, `TOGGLE_INVINCIBLE`, `TOGGLE_FREEZE`, `SKIP_LEVEL`. The app handles quit, entering a name and navigating menus.
- **Phases** · `MENU`, `PLAYING`, `PAUSED`, `LOST`, `WON`. The app uses locally selected screens for instructions, Top 10 and name entry. Capture the score before sending `MENU`.
- **Time** · Use elapsed seconds. When paused, ignore movement and freeze every gameplay clock, including power and respawn delays. Discard elapsed pause time on resume.
- **Proposed defaults** · Three lives, ten levels, 90 seconds per level and 10/50/200 points for a dot, a power pellet and a ghost. Use a short fixed power effect and delayed return. Timeout ends the run. Confirm values and document the chosen behavior.
- **Example controls** · Arrows or WASD, Escape for pause or back, Enter to confirm. F1 toggles invincibility, F2 freezes ghosts, F3 advances the level. Only process cheats during play.

## Snapshot fields

| Field | Format | Meaning |
|---|---|---|
| `phase` | string | Current session phase |
| `grid` | rows of integer masks | Read by `grid[y][x]`, with the top-left at (0, 0) |
| `player` | [x, y] | Logical position in cells, never pixels |
| `ghosts` | four records | Each has `home`, `pos` and `mode`. CHASE and FLEE have positions. RETURNING has a null position until respawn. |
| `pellets`, `powers` | lists of [x, y] | Remaining ordinary and power pickups |
| `score`, `lives`, `level` | integers | Non-negative score and lives, levels start at 1 |
| `seconds_left`, `power_left` | seconds | Two separate clocks, both non-negative |
| `cheats` | list of flags | Active INVINCIBLE and FREEZE toggles |

JSON is a local example format. Pass typed, read-only Python values at runtime. No file exchange between layers is needed.

## Maze agreement

The provided archive contains `mazegenerator-2.1.0-py3-none-any.whl`. Its implementation takes `MazeGenerator(size=(width, height), perfect=False, seed=seed)` and creates `.maze` during construction. The quick-start example using separate width and height keywords fails on this version. Use the assigned wheel as supplied and recheck its interface after reinstalling.

- Bit masks are 1 north, 2 east, 4 south and 8 west. A set bit closes that edge. A value of 15 closes every edge. Two open cells can still have a wall between them.
- Use one shared movement rule for player and ghosts. The UI draws those same edges. Keep the generator and its grid unchanged.
- Choose a positive fixed seed for the first level. This version uses zero for fresh randomness. For later levels use fresh generation. Keep other random choices independent of generator seeding.
- Pick a reachable centre cell. For the proposed fallback, minimise Manhattan distance to (width // 2, height // 2), then y, then x within the reachable component. Check every pickup and corner is reachable. If generation fails, report it cleanly.

## Integration checks

1. **17 Dec** · With size 15×11 and seed 42, the supplied wheel gave 147 reachable cells, start (7, 5) and mask 10 there. The cells (4, 0) and (4, 1) have masks 5 and 3. Moving south across that edge must fail.
2. **18 Dec** · Move up from (7, 5) to (7, 4), collect the dot and return. With the proposed defaults, the score becomes 10 and stays 10 on the return. Check through Python and the window.
3. **22 Dec** · With size 16×12 and seed 42, (8, 6) is sealed. The proposed fallback picks (7, 6). The supplied wheel gave 174 reachable cells. Confirm the live game uses the package and can start the level.
4. **29 Dec** · Check both endings, restart, pause and the Top 10 on the same revision.

These measurements describe the supplied package during planning. They do not establish that the team's future game passes these checks.
