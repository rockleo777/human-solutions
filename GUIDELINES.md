# Content Guidelines

How pages in this repo are written and reviewed. The reader is a person who wants to make the world better and does not know what to actually do. Every page should help them focus their energy on actions that work. These guidelines are what keep the content trustworthy — especially as agents write more of it.

## Structure

- `problems/` — what is wrong. A problem starts as one file; when it earns depth (a country page, a sub-topic), it becomes a folder with `index.md` as the general page and sibling files as deep dives.
- `causes/` — why problems persist. A reference layer; deep pages explain the relevant causes inline and link here.
- `solutions/` — levers. Prefer cross-cutting solutions that hit many problems at once over one solution per problem.
- `cases/` — proof. Real implementations, successes and failures, flat folder named `place-topic.md` (e.g. `edmonton-blanket-rezoning.md`). Grouping happens in index pages, not subfolders.
- "What you can do" is a section inside deep problem and solution pages, not a separate folder. Actions detached from their evidence lose trust.

## Evidence

- Every number gets a source link and a date. No source, no number.
- Prefer primary sources: statistics agencies, public research bodies (e.g. CMHC, Bank of Canada), peer-reviewed studies, official evaluations. News is for events, not magnitudes.
- Distinguish correlation from causation explicitly. Say "associated with" when that is all the evidence shows.
- State confidence where it matters: strong consensus, contested, or early evidence.
- Date-stamp fast-moving facts ("as of Dec 2026") so staleness is visible.
- Qualitative causal claims need support too: cite the study, mechanism, or case behind them, or mark them as hypotheses.

## Honesty

- Steelman the popular explanation before ranking it. Take it seriously, size it with evidence, then place it. A reader who arrived believing it should feel heard and leave with the fuller picture.
- Rank causes by evidence, not by narrative appeal. Root causes, accelerants, and minor factors are different things; say which is which.
- Include failures and trade-offs in cases and solutions. Every lever has costs; name who pays them.
- No invented quotes, testimonials, statistics, or organizations. If an action recommendation names a group, it must exist and have been checked.

## Usefulness

- Every deep page ends with "What you can do", split by time, money, skills, and voice — and honest about which lever is weak for that problem.
- Write for a smart non-expert who cares. Define jargon or drop it.
- Keep pages as short as the evidence allows. This is guidance, not an encyclopedia.

## Page templates

**Deep problem page** (e.g. a country page): the problem sized with numbers → why it persists (causes ranked by evidence) → levers that work → cases → what you can do → sources.

**Solution page:** single goal → why it matters → main lever → what to do → institutions and actors → metrics → related problems → cases → next step.

**Case page:** what they did (intervention, dates) → what happened (before/after numbers, sourced) → why it worked or didn't (which causes it addressed) → what transfers and what doesn't → links to problem and solution pages.

**Cause page:** why it matters → when it becomes harmful → problems it drives.

## Review checklist

Before merging any page:

- [ ] Every number has a source link and date
- [ ] Correlation vs causation stated correctly
- [ ] Popular/opposing explanations sized fairly, not dismissed
- [ ] Failures, costs, and trade-offs included
- [ ] "What you can do" actions are real, current, and checked
- [ ] Cross-links both ways (problem ↔ solution ↔ case) and all internal links resolve
- [ ] Fast-moving facts date-stamped
