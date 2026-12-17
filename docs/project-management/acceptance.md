# Acceptance plan

Use the current subject and peer-review scale at the defense. These are planned checks. All start **unrun**. Record observations in [engine checks](engine-checks.md), [UI checks](ui-checks.md) or [release](release.md). Include the case ID, revision and any failing input. Keep local test programs out of the submitted tree per subject III.3.

| ID | Issue | Subject | Action | Expected result |
|---|---|---|---|---|
| A01 | PM-23 | VIII–X | Open the submitted repo offline. Give the 60-second tour and follow the README links. | Plan, actuals, decisions, risks, owners, tests and release are visible. Both can explain one change. |
| A02 | PM-21 | IX | Inspect root README and try its instructions in a clean clone. | English, exact italic first line with both 42 logins, all sections and accurate AI disclosure. |
| A03 | PM-01 | III | Run make install, run, debug, clean and lint. Check Python version, hints and docstrings. | Python 3.10+, pdb works, caches clear and both lint tools pass with the required flags. |
| A04 | PM-07 | V.1–3 | Run `python3 pac-man.py config.json`. Try zero or two arguments, a wrong extension, missing file and malformed JSON. | Clear error or documented recovery. No Python traceback. Exactly one JSON argument accepted. |
| A05 | PM-07 | V.2–3 | Use # lines, # in a string, unknown keys, missing or invalid values and a changed score. | Comments ignored, strings intact, unknown keys ignored. Warnings and safe defaults for bad values. A valid override takes effect. |
| A06 | PM-03 | V.4, VI.1 | Reinstall the assigned package. Repeat level 1, then advance. Simulate a generator failure locally. | Wheel remains unchanged. First level repeats and later levels request random generation. Failures are handled cleanly. |
| A07 | PM-03 | VI.1–3 | Try two rectangular grids, including a sealed centre. Check edges and all reachable pickups. | Player near centre, four ghosts and four power pellets in corners. Both actor types obey the same walls. |
| A08 | PM-04 | IV, VI.8 | Inspect graphics calls. Compare both grids and the HUD to the live state. | Each graphics function has an MLX equivalent. Score, lives, level and time stay visible. |
| A09 | PM-05 | VI.2, VI.4, VI.6 | Move in all four directions. Try a blocked edge and revisit a collected dot. | No wall crossing or duplicate points. Score rises by X only once. |
| A10 | PM-09 | VI.2–3 | Observe chase, direct hit, simultaneous hits, edge swap and last life. | One life spent per hit event, central respawn, loss at zero lives. |
| A11 | PM-11 | VI.3–4, VI.6 | Collect a power pellet, eat a ghost, wait for expiry and its return. | Y and Z awarded once. Ghosts flee temporarily. Eaten ghost returns to its own corner after the delay. |
| A12 | PM-12 | VI.7–8 | Pause mid-power, wait, resume and return to menu. | No timer or position changes during pause. Resume and menu choices both work. |
| A13 | PM-13 | VI.7 | Clear a level, time out and finish the final level. Start a fresh run. | At least ten levels. Lives and score carry between levels. Timeout follows documented policy. Last clear wins. New game resets state. |
| A14 | PM-16 | VI.5 | Use each documented cheat and start again. Try keys while typing a name. | Review is faster, effects are visible, level skip reaches victory and a new run has no active flags. |
| A15 | PM-14 | VI.8 | Use every menu item. Enter a name on both win and loss, then restart. | Four main choices, instructions, final scores, congratulations on win, name entry and menu return. One save per outcome. |
| A16 | PM-08 | V.5 | Enter 10 and 11 characters, special characters, eleven scores, a negative and a non-integer. | Only letters, digits and spaces up to 10 characters. Ten best non-negative integer scores persist across restart. |
| A17 | PM-08 | V.5 | Start with absent, corrupt and unreadable scores. Save to an unwritable path. | No crash. A clear warning appears for a bad file or failed write. Menu remains usable. |
| A18 | PM-18 | VII | Rebuild from the root script or spec. Run in a new directory without the development setup. | Game loads its assets, config and instructions, saves scores and exits cleanly. |
| A19 | PM-24 | VII | Download the final free private or unlisted build as a reviewer. Rebuild live from the recorded revision. | Both builds launch and finish a game. The reviewer can obtain the package. |
| A20 | PM-23 | III, X | Repeat start, menu, quit and error paths. Each partner changes a small behavior in a disposable branch. | No crashes or resource leaks. Both explain the changes and restore the reviewed revision. |

## Mandatory lint commands

```sh
flake8 .
mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs
```

## README review

- [ ] First line in italics, replacing placeholders with actual 42 logins, `*This project has been created as part of the 42 curriculum by <login1>, <login2>.*`
- [ ] Description, Instructions and Resources. State where AI helped, including planning or drafting issues if used. Explain what you verified yourselves.
- [ ] Configuration, Highscore, Maze Generation, Implementation, General Software Architecture and Project Management. Include the relative link `[Project management](docs/project-management/README.md)`.
- [ ] Include setup, exact CLI usage, controls, package and reviewer instructions. Verify all examples on a fresh checkout.
