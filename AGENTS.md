# Public-ready from the first commit

Treat every branch, commit, attachment, issue, PR and CI log as potentially public, even while this repository is private. Keep this rule in force across sessions.

- Keep internal materials, credentials, private source, real conversations, customer identifiers, raw traces, evaluation IDs, share links and private experiment data out of Git. Keep private work outside this checkout. Never paste it into a commit message or PR.
- Write original synthetic examples from scratch. For third-party material, verify redistribution rights and attribution first. If provenance is unclear, leave it out.
- Stage named files only. Review the complete staged diff and filenames before each commit. Run `python3 scripts/check_public.py` against the index. Pattern checks cannot establish provenance or detect all secrets.
- Enable the optional pre-commit hook per clone with `git config --local core.hooksPath .githooks` if no existing hooks would be replaced.
- If a secret was committed, stop distribution, notify the owner and coordinate rotation and history cleanup. Deleting it in a later commit leaves it in history.
- Changing visibility or licensing requires explicit owner approval. Before publication, review the full history and all branches, including commit metadata and logs.

# Evaluation practice

Keep the core workflow runnable locally. Use synthetic inputs for examples. Distinguish grader checks from measured agent behavior. Never claim skill improvement from a single run or tests whose answers were provided to the agent.

# Portable entry points

Edit skills/eval-creator/SKILL.md as the single source. After editing it or the HTML template, run `python3 scripts/build_start.py` and stage the refreshed start.html. Run `python3 scripts/test_install.py` before committing. Keep the starter self-contained, with no telemetry or external assets.
