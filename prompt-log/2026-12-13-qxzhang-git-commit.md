# Run records name the real commit (#17)
- Date: 2026-12-13
- Author: 張棨翔
- Tool / model: Claude Code / Opus 5.5
- PR: —

## Prompt
Finish #17: `git_commit` in run exports and extraction metadata always read `uncommitted`.

## Output summary
- api and llm: `git_commit()` uses `GIT_COMMIT` from the image build, else `git rev-parse` in a checkout (eval
  scripts, tests), with `+dirty` for uncommitted changes; else `uncommitted`.
- Dockerfiles take a `GIT_COMMIT` build arg; compose passes `${GIT_COMMIT:-uncommitted}`; `.env.example` shows how.
- 3 tests in each service (api 36 → 39, llm 57 → 60). Checked a built llm image reports the build arg.

## Outcome
- Kept: `uncommitted` when the version is not known, so a record never claims a version it did not run.
