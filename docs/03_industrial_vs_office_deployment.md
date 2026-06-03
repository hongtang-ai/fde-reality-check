# Industrial vs. office AI deployment

## Two deployment contexts

Enterprise AI is discussed as one category; **operational reality splits sharply** between office knowledge work and industrial operations. Assessment frameworks must not assume office patterns generalize to plants, utilities, logistics yards, or maintenance shops.

## Office AI deployment (typical profile)

Office programs often target:

- Documents, email, meeting notes, knowledge bases
- Summaries, drafting, search, and internal copilots
- Reporting acceleration and information compression
- Low immediate physical risk when outputs are reviewed before external use

Failure modes still include pseudo-closure, incentive misalignment, and responsibility ambiguity—but **error cost per incident** is often lower and rollback is easier.

## Industrial AI deployment (typical profile)

Industrial programs touch:

- Equipment, lines, utilities, and safety interlocks
- Production rhythm, changeovers, quality holds, and scrap
- Maintenance planning, spare parts, and downtime cost
- Regulatory, environmental, and customer audit trails
- **班组** (shift teams/crews): tacit coordination, handoffs, and peer enforcement of norms

Industrial AI intersects **physical consequence**: injury, environmental release, major downtime, warranty exposure, and regulatory penalties.

## AI is not a deterministic equipment upgrade

Replacing a legacy machine with a **5-axis CNC** is a bounded engineering project: specifications, acceptance tests, known failure modes, trained operators, and maintenance manuals. The equipment behavior is largely deterministic within design limits.

**AI is not that kind of upgrade.**

AI systems:

- Enter **judgment** (classification, prioritization, anomaly suggestion)
- Enter **coordination** (who acts on a signal, when to escalate)
- Perform **information compression** (summaries that may drop nuance critical on the floor)
- Alter **workflow feedback** (if users stop reading raw signals, skills and vigilance atrophy)

Deployment closure on an AI feature does not imply operators trust it, understand its failure modes, or know who owns overrides.

## Judgment, coordination, and feedback loops

Industrial work relies on:

- Context that is messy, sensory, and local (vibration, sound, smell, prior shift notes)
- **班组** culture: who is listened to, how shortcuts are negotiated under pressure
- Clear **responsibility** when a recommendation is wrong

AI that inserts into this environment must be assessed for:

- Whether it **augments** or **replaces** judgment
- Whether escalation paths are faster or obscured
- Whether feedback loops still train human expertise or hollow them out

## Implications for assessment

| Factor | Office-heavy | Industrial-heavy |
|--------|--------------|------------------|
| Risk of wrong output | Reputational, compliance | Safety, production, environment |
| Adoption unit | Individual knowledge worker | 班组, shift, maintenance crew |
| Closure evidence | Usage analytics, quality review | Shift logs, near-miss, downtime, audit |
| White-box requirement | Important for trust | **Critical** for high-risk assists |

See `docs/05_whitebox_ai_assistance.md` for the white-box learning (白盒学习) principle in industrial settings.

## Conclusion

Industrial deployment is **not** office deployment with harder PDFs. Frameworks must weight frontline adoption, responsibility chain, data trustworthiness, and pseudo-closure risk more heavily when physical and regulatory stakes are high.
