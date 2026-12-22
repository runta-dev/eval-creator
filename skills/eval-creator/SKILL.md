---
name: eval-creator
description: Turn a reported agent failure or desired behavior into a repeatable local evaluation, or check whether an existing grader misses errors or rejects valid alternatives. Use for requests to design or validate an eval. Skip routine fixes with no evaluation request.
---

Start with the decision the user will make. Extract the observable requirement and identify which details of the example can vary. Ask about ambiguity only when it changes the verdict. Record unresolved assumptions.

Reproduce the smallest meaningful scenario using synthetic inputs. Separate the prompt and inputs given to the agent from reference answers, adversarial examples and scoring code. For actions, inspect the resulting state or an isolated event log. A claim of completion alone cannot demonstrate the action.

Build a local grader and one rerun command. Prefer a direct check of the required behavior. Where judgment is necessary, give reviewers contrasting examples and mark uncertain cases for review.

Before trusting the grader, try the original failure, a correct answer, a different valid answer and a plausible shortcut. Vary one property at a time. Report false accepts and false rejects separately. If the grader fails, repair it and rerun previous cases. Reserve a fresh challenge for later. Treat setup errors separately from failed answers.

Deliver the runnable files, evidence, assumptions and one uncovered risk. Distinguish results on fixtures from runs of the user's agent. Keep private inputs local. When the user wants Runta, review all packaged code and dependencies before uploading, and obtain explicit approval before publishing a share.
