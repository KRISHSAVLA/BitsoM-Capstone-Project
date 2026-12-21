# Chart specification

## 1. Orders by cuisine
- **Question / rule:** Which cuisines contribute most total orders? A horizontal bar chart is justified by category comparison.
- **Axes:** cuisine (category) on y; total monthly orders (orders/month) on x.
- **Baseline:** zero; truncation would exaggerate differences (lie factor above 1).
- **Colour:** one colour-blind-friendly categorical hue family; use consistent hue by cuisine and saturation only for ordered magnitude; no rainbow.
- **Values:**

| cuisine       |   restaurants |   total_orders |   mean_orders |   mean_rating |
|:--------------|--------------:|---------------:|--------------:|--------------:|
| North Indian  |           192 |          97609 |       508.3802 |        4.0635 |
| Fast Food     |           155 |          72194 |       465.7677 |        3.8124 |
| Biryani       |           116 |          68481 |       590.3534 |        4.1004 |
| South Indian  |           122 |          53990 |       442.5410 |        4.1838 |
| Chinese       |           141 |          53622 |       380.2979 |        3.8902 |
| Pizza         |            97 |          32215 |       332.1134 |        4.0125 |
| Mughlai       |            75 |          24917 |       332.2267 |        4.2032 |
| Desserts      |            96 |          21060 |       219.3750 |        4.5202 |
| Street Food   |            72 |          20337 |       282.4583 |        3.9636 |
| Bakery        |            70 |          16951 |       242.1571 |        4.3551 |
| Continental   |            65 |          10464 |       160.9846 |        4.0751 |
| Healthy Bowls |            56 |           8415 |       150.2679 |        4.2581 |

## 2. Mean orders by price tier
- **Question / rule:** How does average demand differ by price tier? A column chart is justified by comparison across ordered tiers.
- **Axes:** price tier (Budget, Mid, Premium, Luxe) on x; mean monthly orders per restaurant (orders/month) on y.
- **Baseline:** zero to avoid exaggerating differences; lie factor above 1 if truncated.
- **Colour:** ordered single-hue saturation from lower to higher mean; colour-blind-safe, no rainbow.
- **Values:**

| price_tier   |   restaurants |   total_orders |   mean_orders |
|:-------------|--------------:|---------------:|--------------:|
| Mid          |           582 |         252088 |       433.1409 |
| Budget       |           427 |         154358 |       361.4941 |
| Premium      |           203 |          66050 |       325.3695 |
| Luxe         |            45 |           7759 |       172.4222 |

## 3. Cuisine investment score
- **Question / rule:** Which cuisines combine demand, rating and headroom? A ranked horizontal bar chart is justified by comparison.
- **Axes:** cuisine on y; weighted z-score (dimensionless) on x.
- **Baseline:** zero, because positive/negative scores indicate above/below weighted average; truncation can misstate sign and magnitude.
- **Colour:** one colour-blind-friendly hue, saturation ordered by score; no rainbow.
- **Values:**

| cuisine       |   z_mean_orders |   z_mean_rating |   z_restaurants |   score |
|:--------------|----------------:|----------------:|----------------:|--------:|
| Biryani       |          1.7766 |         -0.0978 |          0.2697 |  0.8050 |
| South Indian  |          0.7182 |          0.3220 |          0.4136 |  0.3730 |
| Mughlai       |         -0.0717 |          0.4192 |         -0.7133 |  0.2326 |
| Desserts      |         -0.8798 |          2.0143 |         -0.2098 |  0.2063 |
| Bakery        |         -0.7167 |          1.1836 |         -0.8332 |  0.1634 |
| North Indian  |          1.1897 |         -0.2835 |          2.0920 |  0.0914 |
| Pizza         |         -0.0725 |         -0.5402 |         -0.1858 | -0.1612 |
| Healthy Bowls |         -1.3747 |          0.6958 |         -1.1689 | -0.2448 |
| Fast Food     |          0.8845 |         -1.5470 |          1.2048 | -0.2628 |
| Street Food   |         -0.4281 |         -0.7859 |         -0.7852 | -0.2928 |
| Chinese       |          0.2725 |         -1.1554 |          0.8692 | -0.3842 |
| Continental   |         -1.2979 |         -0.2251 |         -0.9531 | -0.5259 |

## Dashboard layout
Use a tiled layout: cuisine total-orders chart at top left, tier comparison at top right, and the investment-score ranking across the bottom. Selecting a cuisine in the first chart filters the investment view; the reader gets a city filter (Tier-1 city) and a cuisine multi-select. The displayed source tables remain available so exact values can be checked.
