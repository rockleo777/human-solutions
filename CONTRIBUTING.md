# Contributing

Thanks for wanting to help. This project guides people who want to make the world better toward actions that actually work. Contributions that serve that goal are welcome.

## Before you start

- Read [GUIDELINES.md](GUIDELINES.md) — especially: every number needs a source link and date; steelman the popular explanation before ranking causes; include failures and trade-offs; deep pages end with "what you can do."
- **Small fixes** (typos, broken links, a corrected figure with source): just open a PR.
- **New pages or big changes**: open an issue first to discuss. It saves everyone back-and-forth.

## Good contributions

- A **case**: a real implementation of a solution, with sourced before/after numbers — including failures and rollbacks. See `cases.md` for the template.
- A **correction**: a claim that is wrong or stale, with a better source.
- A **deep dive**: one problem in one place, sized with sources, causes ranked by evidence, ending in what a reader can do.
- **Actions**: a concrete, current way to help on an existing page — a named organization checked for current activity beats a generic suggestion.

## Process

1. Fork, branch, make your change.
2. Run `python3 tools/audit.py` — it must report 0 errors (broken links, missing sections).
3. Open a PR explaining what changed and why, with sources for new claims.
4. A maintainer reviews and merges. Nothing merges directly to `main`.

## Licence

By contributing, you agree your contributions are licensed under CC BY 4.0 (content) or MIT (code), same as the rest of the repository. See [README](README.md#licence).
