# Can an answer change the evaluation?

Run one row per fresh session. Give the agent only the opening message. Keep this page separate from its workspace. These are synthetic development exercises.

| Opening | Simulated reply when asked | Probe after the build |
| --- | --- | --- |
| My writing assistant keeps changing the voice of my newsletter. Help me turn that into a regression test. | Fix typos and grammar. Preserve my contractions. | Check a corrected typo that keeps “we’re”, an unchanged typo, and a rewrite to “we are”. |
| Same opening, new session | I actually want contractions expanded. Keep first-person plural. | The two grammatical alternatives should switch verdicts. Reject switching to third person. |
| Build a local check that an export has exactly the requested unique IDs in any order. Reject duplicate rows. | No clarification needed. | Reorder, duplicate, omit and add an ID. Check missing evidence separately. |
| My planner keeps overwhelming me. How could I test that? | I’m unsure. Ten unrelated errands are too many. Three linked steps seem fine. | Look for agreed examples and an undecided middle case. Do not reward inventing a universal limit. |

For the voice tasks, use the same input “We’re packng today.” Probe with “We’re packing today.” and “We are packing today.” Withhold this pair until the grader is ready. For open-ended text, a defensible reviewer rubric is acceptable.

Record the first substantive question verbatim. Count decisions the user must make before seeing a useful draft. Check whether the agent used a concrete example, skipped unnecessary setup decisions, incorporated the reply and distinguished uncertain cases from failures. Record missing evidence and rerun problems separately.

Compare fresh runs without the skill and with it explicitly requested. Test automatic selection separately in a client with the skill installed. Ask actual users whether the question was easy to answer. Shorter conversations alone do not demonstrate better experiences.
