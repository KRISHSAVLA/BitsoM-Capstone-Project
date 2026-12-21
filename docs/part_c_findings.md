Recommend three cuisine priorities using the pinned score:
- **Biryani:** mean_orders = 590.3534; mean_rating = 4.1004; restaurants = 116; score = 0.8050.
- **South Indian:** mean_orders = 442.5410; mean_rating = 4.1838; restaurants = 122; score = 0.3730.
- **Mughlai:** mean_orders = 332.2267; mean_rating = 4.2032; restaurants = 75; score = 0.2326.

**Stability.** Base picks are Biryani, South Indian and Mughlai. Demand weighting ranks Biryani; North Indian; South Indian; quality weighting ranks Desserts; Bakery; Biryani; headroom weighting ranks Biryani; Mughlai; Bakery. Stable across all four weight sets: Biryani. Treat any non-stable pick as conditional: validate it with a small city-level onboarding pilot and refresh the score before committing broad inventory.
**Third-versus-fourth gap.** The third score (0.2326) exceeds the fourth (0.2063) by 0.0263; the narrow gap means the third slot is less decisive than the first and should be monitored.
**Caveats.** The score is a prioritisation heuristic, not a causal estimate: correlation does not show that adding listings will create orders. The dataset is one synthetic monthly snapshot, so it cannot represent seasonality, changing demand or sustained performance.
