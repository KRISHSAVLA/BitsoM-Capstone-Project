# Grounding pack

## Grounding data (synthetic project outputs only)

1. Raw rows: **1,665** — `outputs/part_a_results.txt`, `raw_rows`.
2. Exact duplicates removed: **45** — `outputs/part_a_results.txt`, `duplicate_rows`.
3. De-duplicated blank ratings: **109** — `outputs/part_a_results.txt`, `blank_rating`.
4. Tier-1 listings analysed: **1,257** — `outputs/part_a_results.txt`, `tier1_rows`.
5. Tier-1 total monthly orders: **480,255** — `outputs/part_a_results.txt`, `total_monthly_orders`.
6. Clean mean rating: **4.0872/5** — `outputs/part_a_results.txt`, `mean_rating_clean`.
7. Highest total-orders cuisine: **North Indian, 97,609 orders/month** — `outputs/part_b_results.txt`.
8. Highest mean-orders cuisine: **Biryani, 590.3534 orders/listing/month** — `outputs/part_b_results.txt`.
9. Highest mean-orders price tier: **Mid, 433.1409 orders/listing/month** — `outputs/part_b_results.txt`.
10. Best eligible cuisine-tier cell: **Biryani | Mid, 627.2469 orders/listing/month** — `outputs/part_b_results.txt`.
11. Premium vs Mid test: means **325.3695 vs 433.1409**, one-tailed p **0.0000**, reject H0 at 0.05 — `outputs/part_b_results.txt`.
12. Pizza vs Mughlai test: means **332.1134 vs 332.2267**, p **0.4979**, fail to reject H0 — `outputs/part_b_results.txt`.
13. Base investment ranking: **Biryani, South Indian, Mughlai** — `outputs/part_c_results.txt`.
14. Only **Biryani** is in the top three under all four weight sets — `outputs/part_c_results.txt`.

All facts describe a seeded synthetic dataset, not Swiggy's real performance.

## Decision guidelines

1. Use the pinned weighted score (50% mean orders, 30% mean rating, minus 20% restaurant count) as a prioritisation heuristic, not a forecast.
2. Treat a cuisine as robust only if it remains in the top three under the base and all three alternative weight sets.
3. Do not confuse total orders with orders per restaurant; total volume is affected by the number of listings.
4. For hypothesis tests, use alpha = 0.05 and the stated one-tailed Welch hypotheses. Failure to reject is not proof of equality.
5. Treat the price-tier pattern as observational; city mix, cuisine, promotions and outlet age may confound it.
6. Validate conditional picks with a limited city-level pilot before committing broad catalog investment.

## Guardrails
- Do not ingest or disclose PII. Only aggregated, redacted data may be used.
- Do not describe synthetic data as real Swiggy data.
- Do not infer causality or fabricate unsupported numbers, policies or internal facts.
- Human category leadership retains approval for all business actions.
