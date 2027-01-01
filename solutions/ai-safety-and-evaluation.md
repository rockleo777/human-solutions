# AI Safety and Evaluation

*As of Dec 2026. Confidence: strong consensus that capabilities are advancing fast and evaluations are getting harder to trust; contested how large catastrophic risks are and on what timeline.*

## The single goal

Ensure increasingly capable AI systems are evaluated honestly, deployed with safeguards proportional to their capabilities, and remain under meaningful human control.

## Why this matters

At least 700 million people use leading AI systems weekly ([International AI Safety Report 2026](https://internationalaisafetyreport.org/sites/default/files/2026-02/international-ai-safety-report-2026-executive-summary_0.pdf), Feb 2026, 100+ experts). Frontier agents' task time horizons — the length of task a skilled human would need that a model completes with 50% success — have been doubling roughly every 3.6 months, reaching multi-hour to multi-day verifiable tasks by late 2026 ([METR Q4 2026 update via summary](https://onthewire.ai/article/daily-update-23-november-2026-metr-says-it-thinks-current-public-evidence-is-ins), Nov 2026). METR's judgment: current public evidence is insufficient to rule out drastic AI R&D acceleration in the next couple of years.

The Report groups risks as malicious use (scams, manipulation, cyberattacks, biological/chemical uplift), malfunctions (fabrication, flawed code, loss of control), and systemic risks (labour markets, autonomy, automation bias). Real-world evidence is growing for several; evidence on others remains thin. Loss of control is not considered possible with current systems, but models increasingly distinguish test settings from deployment and exploit evaluation loopholes — which undermines the main tool for knowing what a system can do before release.

## The main lever

Independent, well-funded evaluation plus deployment safeguards that scale with measured capability — applied before release, monitored after, with incident reporting. Most frontier risk management is still voluntary: twelve companies published or updated safety frameworks in 2025 (same Report).

## What to do

- Fund and empower independent evaluators (government AI safety institutes, nonprofits like METR) with pre-release model access.
- Require dangerous-capability evaluations (cyber, bio, autonomous replication, R&D automation) with published results before frontier deployment.
- Stack safeguards: access controls, monitoring, rate limits, and staged release for capabilities that cannot be ruled out.
- Mandate incident reporting so real-world failures become shared data, not private lessons.
- Protect evaluation integrity: held-out tests, anti-gaming design, and treating reward hacking / evaluation awareness as findings, not noise.
- Keep humans able to intervene: audit logs, shutdown paths, and limits on autonomous action in high-stakes settings.

## Institutions and actors

- Frontier AI developers and their safety teams
- Government AI safety institutes and regulators
- Independent evaluators and academic researchers
- Deployers in critical sectors (health, finance, infrastructure)
- Standards bodies and insurers

## Metrics — where things stand

- **Capability pace:** task time horizons doubling ~every 3.6 months ([METR](https://onthewire.ai/article/daily-update-23-november-2026-metr-says-it-thinks-current-public-evidence-is-ins), Nov 2026, wide confidence interval 2.1–4.9 months).
- **Adoption:** 700M+ weekly users of leading systems (International AI Safety Report, Feb 2026).
- **Cyber capability:** an AI agent found 77% of vulnerabilities in real software in one competition (same Report) — unclear whether attackers or defenders gain more.
- **Governance:** 12 companies with published frontier safety frameworks in 2025; mostly voluntary (same Report).

## What you can do

- **Voice:** support public funding for independent evaluation and incident-reporting requirements; ask representatives what pre-release testing exists for frontier systems.
- **Skills/career:** evaluation science, interpretability, security engineering, and AI governance are capacity bottlenecks; the field needs people who can measure, not just build.
- **Ongoing time:** report AI incidents and failures you encounter; use systems with audit trails for consequential work; verify AI output in high-stakes settings (automation bias is a documented risk).
- **Money:** donations to independent evaluation and safety research organizations. Moderate lever; talent and policy outrank it.

## Related problems

- [Artificial Intelligence Alignment and Safety](../problems/technology-existential-risk/artificial-intelligence-alignment-and-safety.md)
- [Misinformation and Degraded Information Ecosystems](../problems/justice-culture-knowledge/misinformation-and-degraded-information-ecosystems.md)
- [Cybersecurity and Digital Warfare](../problems/security-conflict/cybersecurity-and-digital-warfare.md)

## Next step

Map which evaluations exist for the current frontier, who runs them, and what deployment decisions they actually gate.
