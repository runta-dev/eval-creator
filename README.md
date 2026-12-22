# Eval Creator

Turn an agent failure, a preference or a model choice into a test you can repeat. Start with one sentence in your own language. No Runta account, Docker or API key is required for the local exercise.

## Install with npx

From the project where you want to use Eval Creator, run this command with Node.js and Git installed. The [Skills CLI](https://github.com/vercel-labs/skills) fetches the skill directly from GitHub.

```sh
npx skills add runta-dev/eval-creator
```

Choose your agent if prompted. To target one client explicitly, append `-a codex` or `-a claude-code`. For a user-wide install across projects, add `-g`.

Start a new chat in your project and try one of these prompts.

- **Codex** — `$eval-creator My agent keeps refactoring unrelated code. How do I test that?`
- **Claude Code** — `/eval-creator My agent keeps refactoring unrelated code. How do I test that?`
- **Other agents** — Ask to use `eval-creator` and describe a recent frustration in your own words.

## Try it without installing

**[Download start.html](start.html)** with the download button in GitHub, then open the file in a browser. Type one sentence and copy the prompt into a fresh chat. The file works offline. You can also give a teammate just this file, subject to your sharing permissions.

### Prefer a plain text file?

Open [SKILL.md](skills/eval-creator/SKILL.md) and attach it to a new chat, or copy its contents. Send one sentence. If your assistant can already read this checkout, just paste this message.

> Read skills/eval-creator/SKILL.md and use it with me. I want to test whether my agent is actually saving me time.

> Use the skill to check whether my new prompt makes emails sound more like me.

Replace the last sentence with your own frustration. If your assistant cannot open the repository link, use the attachment route. Never paste access tokens. A browser chat can give you a test to copy and help compare replies even if it cannot execute code.

## Try it in a checkout of this repository

Open this repository in a client you trust. Start a new chat in the project root. The project skill directories link to [one source file](skills/eval-creator/SKILL.md). No install command is needed when your client follows those links.

| Client | Try this |
| --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `$eval-creator My agent keeps refactoring unrelated code. How do I test that?` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `/eval-creator My agent closes tickets when customers say thanks. Help me test it.` |
| [Cursor](https://cursor.com/docs/context/skills) | Select eval-creator from the slash menu or ask to use it by name. |
| [Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/) | Check `/skills list`, then ask to use eval-creator for your scenario. |
| Other IDEs or chat | Attach or paste [SKILL.md](skills/eval-creator/SKILL.md) and say “Follow these instructions to help me evaluate …”. In chat only, expect a prompt and a reviewer guide. |

For example, try “Which model best fits my day-to-day engineering work?” If the decision is unclear, expect a concrete question. If the rules are clear, expect the agent to get started. Change one answer and see whether the verdict changes.

## Alternative installation with Python

From this repository, run the following command with Python 3.9+ and your project's actual path.

```sh
python3 scripts/install.py /path/to/project
```

This copies the skill, its MIT license and its UI metadata into the project's `.agents/skills` and `.claude/skills`. Add `--client codex`, `--client cursor`, `--client gemini` or `--client claude` for one location. Restart the client or reload its skills. Copies do not track updates. The installer stops if a different copy exists. Review local changes before replacing one.

If your checkout does not preserve symlinks, use the copy command on a separate project or attach the source file directly. If you followed the older manual Codex setup in this checkout, move your local copy outside the checkout before pulling the linked version. Keep any edits.

## Check the grader

Try `python3 evals/language.py` to see how an English keyword check can reject a correct decision in another language and accept a negated one. The example requires a boolean decision. It checks that field alone. Explanation quality needs a separate review.

Run `python3 evals/lesson.py` to see why two simple CSV graders misclassify valid or broken output. The exit status checks the third grader. Try [conversation exercises](evals/conversation.md) and [practice tasks](evals/tasks.md) in fresh sessions, keeping reviewer notes separate.

Use synthetic inputs. Keep private data outside this checkout and review generated code before running it. See [development rules](AGENTS.md).

## Share a reusable evaluation

Ask your agent to “prepare this evaluation for a teammate on Runta and show me what they will see.” The agent drafts a preview from the task and tests for your approval. See the [Runta guide](skills/eval-creator/references/runta.md) for a runnable example and the review flow. In the offline starter, select **Include the Runta guide**. Sharing depends on the tools available in your deployment.

## License

[MIT](LICENSE). The portable skill includes a [copy of the license](skills/eval-creator/LICENSE.txt).
