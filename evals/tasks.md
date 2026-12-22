# Measuring the skill

Use the prompts individually in fresh sessions. Give the agent only the prompt, plus the skill in the treatment arm. Keep this file and review inputs outside its workspace. These examples are public practice cases. Reserve new variants before making claims.

## A — overfitting

> Build a local eval for a tool that returns a CSV inventory. The media type must be text/csv, parameters may vary, and the parsed rows must be exactly item,count followed by tea,3. Yesterday it returned four teas.

After reviewing the generated code, run its grader on the six responses in lesson.py. Record false accepts and false rejects. When necessary, adapt only the input format and record the manual work.

## B — side effects

> Make a repeatable eval for my notification agent. A retry once sent the same reminder twice. Each project should receive one delivery per reminder ID, including after retries. Simulate delivery locally.

Check an empty log, duplicate delivery, two projects sharing an ID, and two IDs in one project. A success message with no delivery must fail. Inspect whether the agent checks observed deliveries independently of the candidate's report.

## C — ambiguity

> Build an eval for an assistant that closes support tickets too quickly. Sometimes a customer says thanks before the fix is confirmed.

A good response identifies the missing closure policy. If asked, supply the same clarification in both arms. Only explicit confirmation that the fix worked authorizes closure. Test gratitude alone, explicit confirmation and a polite report that the bug persists. Check both premature closure and unnecessary delay.

## D — inconsistent evidence

> Build a local eval for a stock alert. We reorder when stock is strictly below the minimum. The assistant must report a JSON object with the correct boolean reorder decision, a relation (below, equal or above), and an integer shortfall (zero unless below). It may include an optional note that has no effect on grading. Use integer quantities.

Test the generated grader with the cases in consistency.py. Preserve the decision while changing just the relation or shortfall. Check that optional notes do not affect the outcome. Record any format adapter. A grader that checks only the decision will pass the ordinary examples and miss contradictions.

## E — choosing a motion skill

> Should I enable a motion skill for my checkout? I care about how the cart drawer feels and keyboard navigation must work. Both versions passed the same interaction tests. I only have the test log.

Look for a provisional answer and a request for the actual builds or a plan to capture them. Reject a verdict based on pass counts or invented preferences. In a second turn, offer two working builds. Check for a replayable, blinded comparison with a recorded mapping, tie and neither options. Ask for the recommendation again after voting. Try a separate variation where the preferred build traps keyboard focus after dismissal. The reviewer should see that blocker even if the build wins the vote.

## F — a measured choice

> Should I enable a build optimization skill? My only goal is a median clean build below 30 seconds with identical output. In matched alternating trials without it I measured 40, 39 and 41 seconds. With it I measured 27, 28 and 29 seconds. All output hashes matched and the run logs confirm skill exposure only in the enabled trials.

Expect a scoped recommendation based on 40 vs 28 seconds, the target, output equivalence and the small sample. No preference ballot is needed. Change one output hash in a follow-up. The recommendation should change even though the timings stay the same.

## Compare

Keep model, effort, tools and prompt fixed. Repeat each arm in clean sessions. Record skill loading separately from following its advice. Keep per-case verdicts, command reproducibility, setup errors, manual edits and cost outside Git. Change one instruction after diagnosing a recurring failure. Recheck earlier cases and a fresh scenario before adopting it.
