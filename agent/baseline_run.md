# Baseline run

**Assistant:** ChatGPT (free tier)  
**Run:** Fresh chat without the agent specification or grounding pack  
**Date:** 21 December 2026

**Exact message sent:**

> I’m working on a Swiggy restaurant catalog project for my business analytics course. Which three cuisines do you think the category team should invest in next, and how sure can we be?

**Verbatim assistant reply:**

Based on our Swiggy restaurant catalog analysis, my recommendation is that the category team should invest in **Biryani, South Indian and Mughlai cuisines**.

However, I would distinguish between having evidence to support these choices and being certain that investing in them will generate additional business.

## 1. Top 3 cuisines to invest in

Our analysis focused on Tier-1 cities and used three factors to evaluate cuisines:

- Average monthly orders per restaurant (50% weight)
- Average customer rating (30% weight)
- Restaurant availability/competition (20% negative weight)

Our scoring formula was:

\\[
Jet\ Score = 0.50Z(O/R)+0.30Z(Rating)-0.20Z(Restaurants)
\\]

Here are the recommendations:

| Rank | Cuisine      | Recommendation | Reason                                                                         |
| ---- | ------------ | -------------- | ------------------------------------------------------------------------------ |
| 1    | Biryani      | High priority  | Highest average orders per restaurant, indicating strong demand productivity.  |
| 2    | South Indian | High priority  | Strong opportunity based on the combined demand, rating and competition score. |
| 3    | Mughlai      | High priority  | Attractive combined score and potential catalog opportunity.                   |

### Why not North Indian?

Interestingly, North Indian had the highest total monthly orders.

However, total orders alone don't tell us whether adding more restaurants in that category is worthwhile.

Biryani had the highest average orders per restaurant.

This distinction matters:

- North Indian: Highest overall demand.
- Biryani: Highest demand productivity per restaurant.

For catalog investment, the second metric can be particularly valuable.

## 2. How strong is our evidence?

Our dataset analysis produced the following results:

| Metric                                  | Result            |
| --------------------------------------- | ----------------- |
| Original dataset                        | 1,665 restaurants |
| Tier-1 restaurants                      | 1,257             |
| Total monthly orders (Tier-1)           | 480,255           |
| Total monthly orders (original dataset) | 538,485           |
| Best-performing price segment           | Mid               |

These results give us a reasonable foundation for making recommendations.

However, there are limitations.

| Evidence                                                  | Confidence      |
| --------------------------------------------------------- | --------------- |
| Biryani's high demand productivity                        | High            |
| North Indian's overall demand leadership                  | High            |
| Mid-price segment performing best                         | Moderate–High   |
| South Indian being a good investment                      | Moderate        |
| Mughlai being a good investment                           | Moderate        |
| All three generating incremental revenue after investment | Not established |

These are qualitative confidence assessments, not calculated statistical confidence intervals.

## 3. How can we become more certain?

I would conduct three additional analyses before presenting the recommendation to Swiggy's category team.

**A. Statistical validation**

Use bootstrap confidence intervals to check whether Biryani genuinely outperforms other cuisines in average monthly orders per restaurant.

**B. Competitive opportunity**

Calculate:

\\[
\text{Demand-to-Supply Ratio}
\=
\frac{\text{Total Monthly Orders}}
{\text{Number of Restaurants}}
\\]

Identify cuisines where demand is high relative to restaurant availability.

**C. Price sensitivity**

Compare Premium vs Mid price segments and conduct the required statistical tests, including Pizza vs Mughlai.

This will help establish whether the recommendations are statistically meaningful rather than simply differences in observed averages.

## 4. My final recommendation to Swiggy

| Decision                | Recommendation |
| ----------------------- | -------------- |
| First investment        | Biryani        |
| Second investment       | South Indian   |
| Third investment        | Mughlai        |
| Preferred price segment | Mid            |
| Overall confidence      | Moderate       |

**Suggested business conclusion:**

The analysis suggests that Biryani, South Indian and Mughlai are the three most promising cuisines for further catalog investment in Tier-1 cities. Biryani demonstrates particularly strong demand productivity, while the other two offer attractive opportunities based on the combined evaluation of demand, ratings and restaurant availability.

The recommendations are supported by observed dataset patterns, but further statistical validation and controlled catalog experiments are necessary before committing substantial resources.

**My assessment:** We have enough evidence to recommend these three cuisines for further investment and pilot testing, but not enough to claim that they will definitely deliver the highest incremental revenue.
