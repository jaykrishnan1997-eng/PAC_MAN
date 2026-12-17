# PAC_MAN · Project management

**Eray (erraii) and Jay (jaykrishnan1997-eng)** · 16 December 2026 to 5 January 2027

This is the proposed baseline. Keep the original estimates when the plan changes. Record the actual result in the [progress log](progress.md). The team can review this folder from a clean clone without access to GitHub.

| Milestone | Target | What we will demonstrate | Team effort |
|---|---|---|---:|
| W1 · Playable level | 22 Dec | Open a real maze, move, eat, lose a life and start the trial package. | 45 h |
| W2 · Complete game | 29 Dec | Win, lose, enter a name, relaunch and see the score. Freeze features. | 33 h |
| W3 · Defense ready | 5 Jan | Rebuild, download and run the same game revision. Explain the work from a clean clone. | 22 h |

## One shared GitHub repository

Both teammates work in [jaykrishnan1997-eng/PAC_MAN](https://github.com/jaykrishnan1997-eng/PAC_MAN). Each person clones it locally once and pushes a separate branch for each issue. Open pull requests in the shared repository and ask the other teammate to review. After merging, update the local default branch before starting the next issue. No fork is needed.

## Pick work when you are ready

All 24 issues start unassigned. Either person can take either task in a row and switch areas with every new issue. The two columns show work that can proceed in parallel. There are no permanent owners.

- Start with **PM-01** and **PM-02** after a 45-minute agreement on [the interface](contract.md). **PM-03** and **PM-08** are also independent. Keep one active issue per person.
- Whoever claims a ticket owns its listed files until merge. The other person reviews it. Agree on shared file edits in the issue first. If you both claim a ticket, the first visible assignment keeps it unless you agree to swap.
- If you return a task, leave a branch link, the current result and the exact next step. Clear the assignee and move it back to Ready. Rotate who records the weekly outcome.
- The estimates total 100 person-hours. Compare actual effort each week and choose the next task accordingly. A ticket count alone cannot show whether the load is balanced.

## Work schedule

| Slot | Parallel task A | Parallel task B |
|---|---|---|
| 16 Dec | PM-01 · Setup, CLI & contract (4h) | PM-02 · Window & fake session (4h) |
| 17 Dec | PM-03 · Maze adapter & spawns (5h) | PM-04 · Maze view & HUD (5h) |
| 18 Dec | PM-05 · Movement & pickups (5h) | PM-06 · Controls & live demo (4h) |
| 19–20 Dec | PM-07 · Config & error handling (4h) | PM-08 · Persistent Top 10 (4h) |
| 21–22 Dec | PM-09 · Chase, collision & lives (5h) | PM-10 · Trial package (5h) |
| 23 Dec | PM-11 · Flee, eat & respawn (4h) | PM-12 · Ghost states & pause (4h) |
| 27 Dec | PM-13 · 10 levels, clock & pause (5h) | PM-14 · Menus & name entry (5h) |
| 28 Dec | PM-15 · Cheat actions (3h) | PM-16 · Cheat keys & help (3h) |
| 29 Dec | PM-17 · Reinstall & fault tests (4h) | PM-18 · Full package & game loop (5h) |
| 30 Dec | PM-19 · Gameplay regression (4h) | PM-20 · Platform download test (4h) |
| 2–3 Jan | PM-21 · README & evidence (4h) | PM-22 · Playtest & fixes (4h) |
| 4 Jan | PM-23 · Defense & submission (3h) | PM-24 · Live rebuild & release (3h) |
| 5 Jan | Fix or retest remaining failures and verify the submitted tree. | Rebuild only if needed and check reviewer access again. |

A balanced split would be about 50 hours per person. Allow a further 15–25 minutes per working session for reviews. The schedule assumes some weekend work. Keep 24–26 December and 31 December–1 January free. Use 5 January for contingency. If the work slips, cut optional sound, bonus items, extra graphics and distinct ghost personalities first.

**Day 1** · Spend 45 minutes together on coordinate order, timing, terminal states, key names, target OS and ownership. Each person can then start independently. On 18 December, run the first integrated demo. By 22 December, verify the trial package.

## How we use GitHub

Find [unassigned work](https://github.com/jaykrishnan1997-eng/PAC_MAN/issues?q=is%3Aissue%20is%3Aopen%20no%3Aassignee) in Issues. Use [Issues](https://github.com/jaykrishnan1997-eng/PAC_MAN/issues) as the task list and [Milestones](https://github.com/jaykrishnan1997-eng/PAC_MAN/milestones) as weekly goals. A PM code is a scheduling key. Use the actual GitHub number in a branch and PR, for example `feat/17-maze-adapter` and `Closes #17` when the real issue is number 17.

1. Choose an unassigned Ready issue from the current milestone. Assign yourself before coding and move it to In progress. Follow **Backlog → Ready → In progress → Review → Done**.
2. Start a short branch from the latest default branch. For a change to the shared contract, agree on the new field and a compatible default before implementing it.
3. Add a small PR with evidence. The other person runs one acceptance case. Merge into the default branch once the change passes and update the board.
4. If blocked for 30 minutes, link the blocking issue with **Relationships → Mark as blocked by**. Record the reproduction, owner and next check. Switch to a fixture, an independent test or a documentation task.
5. On each working day, spend ten minutes on the demo, next issue and blockers. At each milestone, save actual outcomes in the repository. Include commit IDs and observed behavior so the record remains useful offline.

## One-minute tour

- **0–15 s** · Show this plan, ownership and the first integration date.
- **15–30 s** · Open [progress](progress.md). Compare one target with the actual date, change and related commit.
- **30–45 s** · Explain one real decision or blocker from the [risk and decision log](decisions.md) and its effect on the implementation.
- **45–60 s** · Show one completed [acceptance case](acceptance.md) and the [release record](release.md). Give observed results, including any retest.

## References

The plan follows the supplied Pacman subject v1.5, chapters III–X, and the supplied peer-review scale, pages 2–5. Verify the current assignment before submission. The sample project served as a planning reference. Use the team's own implementation and confirm the exact assigned wheel.
