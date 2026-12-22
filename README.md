# eval-creator
A local-first skill for turning agent failures and expectations into reproducible evaluations, with optional Runta integration.

## Start with a five-minute experiment

A tool must return CSV with exactly two rows, item,count and tea,3. Media type parameters and valid CSV quoting may vary. Predict which mistakes a byte comparison makes, then run `python3 evals/lesson.py` with no dependencies. The first two graders are deliberately flawed. The exit status tests the third grader only.

Read [the skill](skills/eval-creator/SKILL.md) and try [three practice tasks](evals/tasks.md). For the second task, sketch two valid and two invalid delivery logs before reading the review notes. Keep the grader outside the agent's input.

See [development rules](AGENTS.md) before contributing. The staged-file check is optional per clone and supplements manual review.
