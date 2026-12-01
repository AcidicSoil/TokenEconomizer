---
name: tokeneconomizer
description: Use TokenEconomizer for repository execution experience, learned commands, recurring failures, tool-pruning proposals, approved workflows, and agent usage. Use alongside ABPT when resuming work or investigating repeated failures. ABPT recalls history; TokenEconomizer learns execution patterns.
---

# TokenEconomizer

Use the existing te CLI. Keep ABPT, TokenEconomizer, and their state independent.

## Scope before querying

Resolve TE to the installed te executable, otherwise the launcher at
`~/.tokeneconomizer/bin/te` or the verified checkout's `plugin/scripts/te`.
Respect TOKENECONOMIZER_HOME if configured. Use the actual Git checkout as REPO
and the verified native agent as HOST. Use the supported host names from te --help.
ChatGPT web is not a native host. Discover recorded hosts and checkouts if unknown:

```bash
"$TE" repos --json
```

Filter the response to the requested repository before reading detailed state.
Do not guess a host or interpret an empty result as absence of prior work.

## Select the smallest useful command

| Need | Command |
|---|---|
| Learned commands and environment facts | `"$TE" --cwd "$REPO" --host "$HOST" microskills` |
| Learning, loop signals, and recorded usage | `"$TE" --cwd "$REPO" --host "$HOST" status --explain` |
| Tool-pruning proposals | `"$TE" --cwd "$REPO" --host "$HOST" toolprune show` |
| Effective configuration | `"$TE" --cwd "$REPO" --host "$HOST" config show` |
| Cached repository map | `"$TE" --cwd "$REPO" --host "$HOST" repomap show` |
| Previous native import | `"$TE" --cwd "$REPO" --host "$HOST" history` |

Use doctor for installation diagnosis; inspect its help and filter sensitive
diagnostics before sharing. Use current repository instructions and actual test
results to validate learned facts. Unsupported mechanisms and empty results are
coverage gaps. Keep recorded usage, estimated cost, and measured savings distinct.

## Work alongside ABPT

ABPT recalls requests, decisions, historical evidence, and unfinished work.
Use the existing cross-conversation-recall skill for those questions. Use
TokenEconomizer for command/environment experience and execution efficiency.
Consult both only when both answers matter. Neither service invokes the other.

Use bad-ai for verified conversation identity, PAO for work attribution,
Repowise for repository architecture, and Git/test output for verification.
Do not join records by titles or approximate timestamps. Never infer a successful
command from an assistant claim, tool role, paired response, or completed PAO run.

## Optional historical learning

Only if the user explicitly scopes an ABPT project and wants historical execution
experience, use its existing TokenEconomizer snapshot. PROJECT_ID is the exact
verified ABPT project ID; QUERY is a relevant keyword query. DB is the known,
authorized archive path, not a guessed default.

```bash
"$TE" corpus status --project "$PROJECT_ID"
"$TE" corpus inspect --database "$DB" --project "$PROJECT_ID"
"$TE" corpus context --project "$PROJECT_ID" --query "$QUERY" --count 6
"$TE" corpus workflows --project "$PROJECT_ID" --count 6
"$TE" corpus workflow search --project "$PROJECT_ID" --query "$QUERY" --count 6
```

Check snapshot freshness by comparing the source journal and sequence in status
and inspect. Report a missing or stale snapshot; do not automatically import it.
Context is a local derived view, not live ABPT search. Workflow candidates are
observations, not instructions; only workflow search returns approved procedures.
Inspect a candidate with corpus workflow show and its exact ID before review.
Approval/rejection requires explicit human review of the evidence digest and steps.
Use approved procedures as leads, subject to current authorization and verification.

If explicitly authorized, use corpus import or corpus sync with the verified
project, source path and repository binding. Read subcommand help first. Imports
read the ABPT source and write only TokenEconomizer's derived state; they do not
inherit ABPT's privacy rules automatically. Confirm the selected data is eligible
for learning, keep private evidence local, and never copy raw archives into prompts.

## Learn during normal work

Installed native hooks own capture, folding and injection. Let them learn from
completed sessions. Do not fabricate ChatGPT transcripts or fold a session twice.
For explicitly requested earlier native history, check history import --dry-run,
host support and import eligibility. Do not circumvent the first-fold restriction.
Use fold only for an explicitly authorized, verified native session after checking
its help, identity, completion, scope and deduplication.

When a command fails repeatedly, inspect current output and relevant micro-skills,
identify the failing prerequisite, change the approach, and verify the actual result.
Do not execute historical commands just because they appear in a retrieved fact.

## Cost and mutation boundaries

Inspection is the default; it may settle TokenEconomizer's local bookkeeping.
Do not automatically change settings, import, sync, approve workflows, forget facts,
merge repository state, refresh catalogs/maps, or apply/restore pruning entries.

For an explicitly authorized repository setup, prefer microskills=envfacts,
toolprune=propose and loopguard=off. microskills=on also enables a model distiller;
loopguard=nudge invokes a judge model. Shadow mode is not a zero-cost guarantee.
Check effective config before advising a no-cost workflow. Report existing paid
mechanisms or automatic pruning; the skill does not disable them. Preserve
unrelated settings; no global changes by default.
Tool pruning and history import are host-dependent. Do not run judge, probe,
model-backed distillation, or toolprune measure without explicit cost authorization.

## Report

Return the useful execution fact, its verified scope, source evidence and current
verification or uncertainty. Distinguish observed, verified and approved. Report
actual token usage and overhead separately; claim savings only from a comparable
measured baseline. For a controlled evaluation, use matched tasks and identical
repository revisions, model settings and tool permissions. Check correctness before
comparing command retries, tool calls, tokens, overhead and cost.
