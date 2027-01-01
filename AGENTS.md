# AGENTS.md

How autonomous agents work on this repo. Jeff set this up on 2026-12-31. Phase 1 (current): discuss in chat first, then implement what was agreed — no scheduled autonomous runs yet. Phase 2 (later, when Jeff says so): one issue per day, branch + PR, Jeff or bananamanfrommoon-design merges. Never push to `main` directly, never auto-merge.

## The daily loop

1. Pull latest `main` in `~/workspace/repos/human-solutions` and verify HEAD matches `origin/main`.
2. Check open PRs and their review comments first. If a PR has requested changes, address those before starting anything new. If 3+ agent PRs are already open awaiting review, skip new work that day and just report.
3. Pick the lowest-numbered open issue that is not already claimed (no claim comment, no open PR referencing it). Claim it with a comment before starting.
4. Work on a branch named `agent/issue-<n>-<slug>`. One issue per branch, one PR per issue, PR body says `Closes #<n>`.
5. Verify every internal markdown link in the repo resolves before pushing.
6. Open the PR, comment the PR link on the issue, and report to Jeff in chat with the PR link and a one-line summary.

## Guardrails

- Factual claims need sources. Cite reputable sources (CRA/WHO/IPCC/UN agencies, peer-reviewed, primary data) with links and dates. If you cannot verify a number, do not write it.
- Follow the existing page patterns: problem pages (Problem / Causes / Likely cause layers / Impacts / High-level solutions / Related solutions / Next steps), solution pages (single goal / why it matters / main lever / what to do / institutions and actors / metrics / related problems / next step), cause pages (why it matters / when it becomes harmful).
- Cross-link both ways: new solution pages get linked from their problem pages and from `solutions.md`; new problems/causes get added to `important-problems.md` / `causal-layers.md`.
- Do not delete pages, rename files, restructure categories, or change page patterns without an issue from Jeff asking for it.
- Keep pages concise. This is a map, not an encyclopedia.
- If the backlog is empty, propose new issues (create them, labelled as proposals in the body) instead of inventing work silently, and report that.
- Anything Jeff and Blinku157 discuss in chat that changes direction becomes a GitHub issue so it enters the queue.

## Repo facts

- Owner: rockleo777. Contributor with write access: bananamanfrommoon-design.
- Content only: 48 problem pages, 17 cause pages, 5 solution pages (as of 2026-12-31). No build, no tests beyond link checking.
