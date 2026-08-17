# agent-toolbox-demo

A tiny toolbox of independent, dependency-free Python CLI utilities, built to
demonstrate a multi-agent orchestration workflow: several different coding
agents (different vendors) each implement one self-contained tool in its own
git worktree and open its own pull request; a different-vendor agent then
cross-reviews each PR before a human merges.

## Tools

Each tool lives in `tools/<name>.py`, is stdlib-only, and has tests in
`tests/test_<name>.py`. Run tests with:

```
python -m pytest
```

Planned tools (filled in below as each agent's PR lands):

- `tools/wordcount.py` — word frequency counter (reads a file or stdin)
- `tools/passgen.py` — random password generator
- `tools/tempconvert.py` — converts a temperature between Celsius, Fahrenheit,
  and Kelvin from the command line, e.g.
  `python -m tools.tempconvert 100 --from c --to f` prints `212.0`

## How this repo was built

This repo was assembled by an orchestrator (polly) that dispatched each tool
above to a different coding-agent vendor running in its own git worktree, and
had a different vendor cross-review each resulting PR. See closed/merged PRs
for the trail.
