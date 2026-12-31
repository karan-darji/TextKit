# Strict validation

1. Write the candidate. Do not show it yet.
2. Have a separate agent check it, and wait for the result. Use `textkit-validator` if the host lists it (possibly prefixed, as `textkit:textkit-validator`); otherwise start a general subagent and give it the path to `agents/validator.md` to follow, without reading that file yourself.
   Send only the operation, the user's instructions, the source and the candidate. For humanize, add the path to `references/humanizer-checklist.md`; for Gujarati or Hindi, the path to that language file. Leave out your reasoning, the conversation and other modules.
3. `pass`: return the candidate. `fail`: fix only the reported issues, once, send it for one final check, and wait for that result too.
4. Stop there. One correction, two validator runs and four model calls are the maximum. Validators never start agents.
5. If a problem remains, or the status is `needs_review`, return the best version plus one line naming the open issue.

If no separate agent can run, or it fails, review the candidate yourself against `agents/validator.md` and add: "Independent validation was unavailable; I reviewed this myself." Never describe self-review as independent.

You are the writer. Only if the user asks for a separate writer, give one `agents/writer.md`.

Show the JSON findings only if asked.
