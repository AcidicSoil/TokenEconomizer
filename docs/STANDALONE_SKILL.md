# Standalone agent skill

TokenEconomizer is an independent execution-learning utility. ABPT owns historical
recall. Agents may consult both, but neither runtime depends on the other. No
additional MCP server, scheduler, shared database or service is required.

## Install

From a stable TokenEconomizer checkout on Linux/WSL:

```sh
python3 scripts/install_agent_skill.py
python3 scripts/install_agent_skill.py --skills-dir ~/.agents/skills --skills-dir ~/.claude/skills
```

The first command installs into the shared agent skills directory; the second
also exposes the skill to Claude Code's personal skill directory. Use only the
directories actually discovered by the chosen host. A symlink points to the
versioned skill, so updates follow the checkout. Re-running is safe; existing
unrelated skills are not overwritten. Install does not change plugin settings.
Use a new agent session to refresh its skill inventory if necessary.

## Plan and acceptance

| Phase | Gate |
|---|---|
| Inventory | Native CLI and host support verified; no new interface. |
| Skill | One canonical skill; explicit repo/host or corpus project. |
| Install | Links resolve, repeated installs are no-ops, collisions preserved. |
| Offline behavior | Run documented inspection commands against real CLI with isolated state; preserve archive and repo. |
| Native hooks | Existing offline hook tests prove learning and subsequent injection. |
| Live evaluation | Compare independently reviewed tasks using the same checkout, model and permissions, with and without the skill. |

Run offline checks:

```sh
python -m pytest -o addopts= -q tests/test_standalone_skill.py tests/test_corpus_import.py tests/test_live_hooks.py
```

For live evaluation, choose completed engineering tasks with independently
verified expected outcomes. Include a repeated environment error, an unfamiliar
repository, an approved procedure, a stale/missing history case, and a task where
no historical lookup is necessary. Use separate state copies, equal starting
context, comparable provider settings and no side calls unless authorized.
Score correct scope, evidence grounding, task verification and inappropriate
mutations first; report retries, tool calls, input/output/cache tokens, plugin
overhead and total cost separately. Do not claim savings from fixture tests or
historical counts. Live model execution requires separate cost authorization.

The optional corpus reader accesses an authorized ABPT archive read-only.
It does not inherit ABPT privacy rules; only import eligible project data.
Keep ABPT unchanged and use its native retrieval tools for actual recall.
