# Git and Orca workflow

Keep two permanent Orca workspaces, each on its matching branch.

- `main` is the stable workspace for builds and releases.
- All agents share `dev` for development, fixes, experiments, tests and commits.
  Reuse this workspace for every task. Do not create per-task branches,
  workspaces or pull requests.

## Working on dev

1. Check `git status --short --branch` before editing. If you are on `main`,
   move to the existing `dev` workspace. Coordinate overlapping edits with
   other agents and preserve changes made by others.
2. Run `python3 smoke_test.py` from the project root. It uses a temporary
   home and offscreen QML. Never publish a release from `dev`.
3. Stage only your changes, review the staged diff and commit as Seth
   without AI credits or trailers. Push development commits to `origin/dev`.
   Both branches are public. Keep secrets, captured links and private
   notes out of Git.

## Releasing

When Seth is ready to release, open a single `dev` to `main` pull request
on GitHub. Merge only on Seth's instruction.
Prefer a merge commit to preserve ancestry.

Keep both branches and workspaces after the merge. Sync `dev` with the
updated `main` using `git merge --ff-only main` in the `dev` workspace.
If new development prevents a fast-forward, coordinate with the other
agents to merge `main` into `dev` without rewriting history.
