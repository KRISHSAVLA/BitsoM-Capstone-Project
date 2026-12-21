# Part B — Findings

**(a) Cuisine volume.** North Indian leads total monthly orders with 97609; Biryani leads mean monthly orders per restaurant at 590.3534. These differ because total orders combine average outlet demand with the number of restaurants, while the mean removes the listing-count effect.

**(b) Price tier and cell.** Mid has the highest mean at 433.1409 orders per restaurant (the value is the Mid-tier mean). The strongest eligible cuisine-price cell is Biryani | Mid at 627.2469 orders per restaurant, among 26 cells with at least 10 listings.

**(c) Test 1 — Premium versus Mid.** H0: mean(Premium monthly orders) ≥ mean(Mid monthly orders). H1: mean(Premium monthly orders) < mean(Mid monthly orders). At alpha = 0.05, p = 0.0000 and we reject H0. The sample means are 325.3695 and 433.1409 respectively. A Type I error would mean concluding that Premium listings receive fewer orders on average than Mid listings when that conclusion is false.

**(d) Test 2 — Pizza versus Mughlai.** H0: mean(Pizza monthly orders) ≥ mean(Mughlai monthly orders). H1: mean(Pizza monthly orders) < mean(Mughlai monthly orders). At alpha = 0.05, p = 0.4979; we fail to reject H0. This is not proof that Pizza does at least as well, nor proof that the means are equal; the test may simply lack evidence to detect a difference. A Type II error would mean failing to detect a real lower mean for Pizza when it exists.

**(e) Caution.** City mix, cuisine composition, outlet age, promotions or brand strength could be lurking variables behind the price-tier pattern; the observational synthetic snapshot shows association, not causation.
