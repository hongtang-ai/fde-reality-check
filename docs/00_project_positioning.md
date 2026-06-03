# Project positioning

## Why FDE became prominent in the AI era

Large language models and enterprise AI products created a gap between **what vendors can ship** and **what customers can operationalize**. Palantir-style Forward Deployed Engineering (FDE) emerged as a credible pattern: engineers embedded with the customer, mapping data and workflows, iterating on the platform in situ, and feeding product requirements from the field.

In the AI era, that pattern gained urgency. Models are probabilistic, context-dependent, and sensitive to local data quality and process design. Generic implementation playbooks fail when every enterprise has different systems, politics, and risk tolerance. FDE promises **customer proximity**, faster learning loops, and deployment that matches real workflows—not slide decks.

## Why FDE is not only a technical role

FDE is often described with engineering skills: APIs, data modeling, ontology design, security, and iteration speed. That description is necessary but insufficient.

Enterprise AI/FDE deployment is a **complex management problem**: who approves changes, how teams absorb new responsibilities, how incentives shift when tasks are automated or compressed, and how frontline workers interpret “efficiency” as support or threat. FDE engineers may catalyze technical progress, but they do not single-handedly rewrite organizational absorption capacity.

Treating FDE as “super consultants who also code” misses the structural limits: resistance, inertia, responsibility redistribution, and capital–labor tension are not bugs in the integration layer.

## Why AI companies and capital need rapid enterprise deployment

For AI vendors and investors, enterprise logos, recurring revenue, and reference cases depend on **speed to visible deployment**. Sales cycles, board narratives, and competitive pressure reward:

- Signed pilots that convert to production narratives
- Executive demos and “AI transformation” announcements
- Measurable efficiency stories (headcount, cycle time, cost)

Capital and product roadmaps are tuned to **closure at deployment speed**: contracts signed, environments live, dashboards green. That clock is not the same clock as **operational closure**, which requires habit change, trust, training, and stable accountability over quarters or years.

## Why enterprise operational closure cannot be forced at capital speed

Operational closure (运行闭环) means the new system is embedded in daily work: exceptions are handled, errors are owned, data is maintained, and the process survives turnover and budget cycles. That requires:

- Absorption by existing teams, not parallel “innovation” teams that evaporate
- Aligned incentives so frontline users benefit from participation
- Clear responsibility chains when AI assists or recommends
- Management continuity beyond the initial sponsor

Forcing these outcomes on a quarterly or pilot timeline often produces **pseudo-closure (伪闭环)**: documentation complete, training hours logged, audits passed—without sustained behavior change.

## Deployment closure vs. operational closure

| Concept | What “closed” means | Typical signals | Failure mode |
|---------|---------------------|-----------------|--------------|
| **Deployment closure** | Project delivered per statement of work | Go-live date, UAT sign-off, integration tests | “We deployed AI” with low daily use |
| **Demo closure** | Executive narrative satisfied | Keynote, board deck, press | Optics without shop-floor adoption |
| **Reporting closure** | Metrics and reports exist | Dashboards, monthly AI KPIs | Reporting without process change |
| **Operational closure** | Work actually runs through the new model | Sustained usage, owned exceptions, audits that match reality | Rare; the target of this project |

**Deployment closure** is a necessary milestone, not a sufficient outcome. FDE / OpsClosure exists to make the distinction explicit and to assess whether a program is on a path to **operational closure** or repeating patterns seen in 6S/lean rollouts—expensive launches, temporary compliance, no sustained loop.

## Implication for this project

Assessment should score **pseudo-closure risk** and **operational closure probability** alongside technical readiness. Tools and case libraries should document failures where integration succeeded and operations did not.
