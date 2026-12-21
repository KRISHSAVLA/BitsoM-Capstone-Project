# KPI tree — Tier-1 monthly orders

## North Star

**Monthly orders across Tier-1 listings:** 480255 orders.

`North Star = tier1_rows × mean_monthly_orders = 1257 × 382.0644 = 480,254.9508`. The tiny difference from the reported total is caused by displaying the mean to four decimals.

## Influencing metrics

| Metric | Formula / value | Owner | How it moves the North Star |
|---|---|---|---|
| Active Tier-1 listings | `tier1_rows` = 1257 | Catalog Operations Lead | More valid listed restaurants can increase the total if they generate orders. |
| Average monthly orders per listing | `mean_monthly_orders` = 382.0644 | Category Growth Lead | Higher average demand raises the total at a fixed listing count. |
| Mid-tier listings | `tier_Mid` = 582 | Pricing & Category Manager | A tier mix aligned with demand can improve the number of orders per listing. |
| Chain listings | `chain_restaurants` = 245 | Key Accounts Lead | Chain coverage can expand catalog availability and order capacity, but must be balanced against variety. |

## Guardrails

| Guardrail | Current value | Owner | Potential harm while growing orders |
|---|---:|---|---|
| Clean mean rating | `mean_rating_clean` = 4.0872 / 5 | Customer Experience Lead | Growth tactics may add low-quality listings or reduce service quality. |
| Chain share | `chain_restaurants / tier1_rows` = 245 / 1257 = 19.4909% | Catalog Diversity Lead | Over-concentrating on chains can reduce independent-restaurant variety. |
| Blank-rating share | `blank_rating / rows_after_dedupe` = 109 / 1620 = 6.7284% | Data Quality Lead | Rapid onboarding can increase listings with insufficient rating coverage. |

**Interpretation:** This is a descriptive tree of what happened in the synthetic monthly snapshot. Part C adds a prescriptive prioritisation score for where catalog investment could go next; it does not establish causal effects.
