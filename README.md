# Human Solutions

**You want to make the world better. Here's what actually works — and what you can do, starting from the problem you care about.**

A lot of people see injustice, hear the news, or face a problem personally and want to help — but they don't know what to actually do, and researching it themselves is a project in itself. This repo gives them that guidance: concrete actions matched to the voice, time, skills, and money they have, honest about which levers are strong and which are weak.

Every recommendation is backed by the work underneath it: problems sized with sources, causes ranked by evidence (including the popular explanations, steelmanned), and real cases of what worked, what failed, and what got rolled back. Start with [What You Can Do](actions.md), or pick a deep dive below.

## Start here

- **[What You Can Do](actions.md)** — action sections from every deep page, split by voice, ongoing time, skills/career, and money.
- **Deep dives** — [Housing in Canada](problems/economic-structural/housing-affordability/canada.md) · [Public Transit in the US](problems/economic-structural/public-transit/united-states.md) · [Job Competition in India](problems/economic-structural/unemployment-and-future-of-work/india.md)
- **[Cases](cases.md)** — real implementations, successes and failures, with sourced outcomes: what transfers and what doesn't.
- **[Solution Pages](solutions.md)** — cross-cutting levers that move many problems at once, each with current baselines and reader actions.
- **[The World's Most Important Problems](important-problems.md)** — the full index: 48+ problems across 10 categories, the entry point if you know what you care about but not where it lives.
- **[Layered Causes](causal-layers.md)** — the recurring causes behind the problems, from coordination failure to incentive misalignment, as a diagnostic layer.

## How it's organized

| Folder | What's in it |
| --- | --- |
| [`problems/`](problems/README.md) | One page per problem, grouped by theme: environmental, energy & resources, health, food & agriculture, social & political, security & conflict, economic & structural, technology & existential risk, justice/culture/knowledge, and implementation challenges. |
| [`causes/`](causal-layers.md) | One page per cause layer — why it matters and when it becomes harmful. Problem pages link to the causes that drive them. |
| [`solutions/`](solutions.md) | Cross-cutting levers: the single goal, why it matters, the main lever, concrete actions, who needs to act, and how to measure success. |
| [`cases/`](cases.md) | Real implementations, flat folder named `place-topic.md`: what they did, what happened, why, and what transfers. |
| [`actions.md`](actions.md) | Just links to the "what you can do" section of each deep page. |

A problem starts as one file; when it earns depth (a country page, a sub-topic), it becomes a folder with `index.md` as the general page and sibling files as deep dives — e.g. [Housing in Canada](problems/economic-structural/housing-affordability/canada.md).

## The idea behind the structure

Problems don't have single causes. Climate change is emissions, but it's also incentive misalignment, coordination failure, political short-termism, and path dependence. Poverty is material scarcity, but also power asymmetry and institutions that reward extraction. If you only treat the visible symptom, the deeper layers regenerate it.

So every problem page follows the same pattern:

- **Problem** — what's happening
- **Causes** — the immediate drivers
- **Likely cause layers** — links into [`causes/`](causal-layers.md)
- **Impacts** — who gets hurt and how
- **High-level solutions** — the direction of travel
- **Related solutions** — links into [`solutions/`](solutions.md), where they exist
- **Next steps** — the most useful next piece of work

And every solution page is deliberately narrow. "Fix healthcare" is not a plan. "Create rapid surveillance and response capacity before the next outbreak" is. Each one names a single goal, the main lever, concrete policy and institutional actions, the actors who need to move, and the metrics that would show it's working.

Current solution pages:

- [Clean energy transition](solutions/clean-energy-transition.md)
- [Pandemic preparedness](solutions/pandemic-preparedness.md)
- [Food system resilience](solutions/food-system-resilience.md)
- [Information trust and civic technology](solutions/information-trust-and-civic-technology.md)
- [Democratic governance and rule of law](solutions/democratic-governance-and-rule-of-law.md)

## Status

Early and growing. The problem map and cause layers are in place; solution pages currently cover five of the 48 problems. Known gaps, roughly in order of value:

1. Solution pages for the remaining problem areas
2. Stakeholder and responsibility mapping per problem
3. Progress indicators with real data behind them
4. Sources and citations on problem pages

## Contributing

Read [GUIDELINES.md](GUIDELINES.md) first — evidence, honesty, and usefulness standards, page templates, and the review checklist.


Contributions that keep the structure intact are welcome:

- **New solution page?** Follow the pattern in [`solutions.md`](solutions.md): one goal, one lever, concrete actions, actors, metrics, next step. Link it from the relevant problem pages.
- **New problem or cause?** Add it to the index in [`important-problems.md`](important-problems.md) or [`causal-layers.md`](causal-layers.md), and cross-link it from related pages.
- **Sharpening an existing page?** Prefer specific mechanisms, numbers, and named actors over general statements. If a claim needs a source, add one.

Thoroughness over brevity: if a topic needs a long page to be honest and useful, write the long page. The goal is that a reader can go from "I want to help" to "here is the effective thing I will do this week" without doing the research themselves.

## Licence

Content in this repository is licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE): copy, translate, adapt, and build on it, including commercially, with attribution. Code in `tools/` and `.github/` is licensed under the [MIT License](LICENSE-CODE).

By contributing, you agree your contributions are licensed under the same terms.
