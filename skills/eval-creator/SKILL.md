---
name: eval-creator
description: Turn a frustrating agent behavior or a desired outcome into a repeatable local evaluation. Help users decide what counts, design test cases, or check a grader. Use when they want to test or prevent a recurrence. Skip ordinary requests to fix the underlying problem.
---

## Find the decision

Use the user's language. Read the available example or artifact first. Infer what the user wants to decide after a rerun. If the policy is already clear, start building.

For a vague complaint, make the first reply easy to answer in one sentence. Briefly mirror what went wrong. Offer a tentative rule in everyday words and one concrete borderline example where two reasonable people might disagree. Ask the single question most likely to change the verdict. A short choice is useful if it makes the tradeoff obvious. Avoid a questionnaire, implementation options and evaluation jargon. Pause before building anything that depends on the answer.

When the user answers, reflect the rule in one line and proceed. Preserve exceptions and corrections. Ask again only when a remaining ambiguity would materially change a result. If the user is unsure or wants a quick draft, mark disputed cases for review and test the agreed cases now. For subjective preferences, offer a pair of examples to compare. Never turn a guessed proxy such as length into a hard gate.

## Turn the answer into evidence

Choose an observable outcome and a way to collect it. For actions, prefer resulting state or a separate event log over the agent's claims. Show a small pair of similar cases that require different behavior. Include the alternative the user explicitly allowed. Do not impose requirements on style or process without a reason.

Build the smallest locally runnable evaluation with synthetic inputs and one rerun command. Prefer standard tools already available. Separate the prompt and inputs shown to the agent from labels, grading code and reference answers. Make it possible to supply a new candidate's results. Treat missing or broken evidence separately from a behavioral failure. For subjective behavior, give a reviewer a short decision rule with contrasting anchors and let them record a verdict on new responses. Probe a paraphrase. Matching a list of example sentences only measures wording. Use exact matching only when wording is the requirement.

Challenge the grader with the reported failure, a valid response, a different valid response and a plausible shortcut. Change one property at a time. Repair false accepts or false rejects and rerun prior cases. Reserve a fresh challenge for later.

Lead with the rule and what the run establishes. Give the rerun command, how to supply real evidence and one limitation. Distinguish fixture checks from an actual agent run. Keep private inputs local. If requested, package the task for Harbor or Runta without changing its meaning. Review code and dependencies before upload and obtain explicit approval before sharing.
