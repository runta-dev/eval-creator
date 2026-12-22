# eval-creator
A local-first skill for turning agent failures and expectations into reproducible evaluations, with optional Runta integration.

## Try the skill in Codex

From a fresh clone, run these commands at the repository root. This installs the skill for this checkout only. If the destination already exists, review your local copy before updating it.

```sh
mkdir -p .agents/skills
test ! -e .agents/skills/eval-creator && cp -R skills/eval-creator .agents/skills/
```

Start a new Codex chat in this checkout and try a real frustration in your own words. For example,

> $eval-creator My coding assistant fixes the bug but keeps refactoring unrelated code. Help me turn that into a repeatable local test.

Try changing your answer about whether adding a regression test is allowed. Check that the verdict actually changes. No Runta account or Docker setup is required for this exercise. Use synthetic examples and keep private inputs outside the repo.

[Conversation exercises](evals/conversation.md) cover ambiguous requests and cases where the agent should get straight to work.

## Start with a five-minute experiment

A tool must return CSV with exactly two rows, item,count and tea,3. Media type parameters and valid CSV quoting may vary. Predict which mistakes a byte comparison makes, then run `python3 evals/lesson.py` with no dependencies. The first two graders are deliberately flawed. The exit status tests the third grader only.

Read [the skill](skills/eval-creator/SKILL.md) and try [three practice tasks](evals/tasks.md). For the second task, sketch two valid and two invalid delivery logs before reading the review notes. Keep the grader outside the agent's input.

See [development rules](AGENTS.md) before contributing. The staged-file check is optional per clone and supplements manual review.
