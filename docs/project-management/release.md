# Build and download record

The person running each release check updates this page with what actually ran. Keep platform tokens, private access keys and credentials outside the repository. Record the platform name and safe page URL or explain how the reviewer obtains access.

| Check | Target | Status | Revision and OS | Command or route | Observed result and follow-up |
|---|---|---|---|---|---|
| PM-10 · first packaged launch | 22 Dec | Unrun | | | |
| A18 · packaged win and loss | 29 Dec | Unrun | | | |
| PM-20 · independent download | 30 Dec | Unrun | | | |
| A19 · final rebuild and download | 4 Jan | Unrun | | | |

## What to verify

- [ ] The repository contains all sources and the root contains a reproducible build script or spec.
- [ ] The free game is available privately or unlisted on a public gaming platform. Check that the reviewer can download it.
- [ ] Run outside the repository with bundled dependencies and readable instructions for controls, settings, options and the configuration path.
- [ ] Edit a configuration value, play, submit a name, quit, reopen and check persistence. Confirm the save location is writable.
- [ ] Record the tested game commit and corresponding uploaded version. Rebuild live and repeat after any game changes.
