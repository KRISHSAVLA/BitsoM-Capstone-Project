# Verification log

I checked claims in the guided reply against the committed outputs and the project brief. The data is synthetic, so none of these figures describe Swiggy's actual operations.

| # | Claim from the guided reply | File and value checked | Verdict |
|---|---|---|---|
| 1 | “Biryani has the highest average monthly orders per restaurant: 590.3534.” | `outputs/part_b_results.txt`: `top_cuisine_by_mean_orders = Biryani`; `top_cuisine_mean_orders = 590.3534`. | Supported |
| 2 | “It is the only cuisine that remains in the top three across all four scoring approaches tested.” | `outputs/part_c_results.txt`: `stable_in_all_four = Biryani`; `count_stable_in_all_four = 1`. | Supported |
| 3 | “South Indian ranks second in the base investment ranking.” | `outputs/part_c_results.txt`: `pick_2 = South Indian`. | Supported |
| 4 | “Mughlai ranks third in the base investment ranking.” | `outputs/part_c_results.txt`: `pick_3 = Mughlai`. | Supported |
| 5 | “The findings come from a seeded synthetic dataset, not actual Swiggy operating data.” | `README.md`: Data limitation; the project uses a deterministic synthetic dataset and no real Swiggy records. | Supported |
| 6 | “Highest Confidence,” “Moderate,” and “Lower” confidence labels for the three picks. | `outputs/part_c_results.txt`: stability is reported, but no calibrated confidence values or confidence bands are computed. | Unsupported as measured confidence; these are qualitative judgments. |

## Defects and limitations found across the replies

1. The baseline calls the formula a “Jet Score.” The project defines the measure as `score` in Part C; no “Jet Score” metric is defined in the brief or outputs.
2. The baseline recommends conducting Premium-versus-Mid and Pizza-versus-Mughlai tests as additional work. Both tests are already reported in `outputs/part_b_results.txt` as `test1_*` and `test2_*`; the reply overlooks completed analysis. It also proposes bootstrap confidence intervals, which are not part of the supplied evidence.
3. The guided reply assigns High, Moderate and Lower confidence labels. The sensitivity results support describing Biryani as the most stable pick, but the project does not calculate a confidence measure that substantiates those labels.

## Prompt-matching note

The baseline prompt included an introductory sentence about the course project. The guided run used only “Which three cuisines should Swiggy’s category team invest in next, and how sure are we?” The two transcripts are preserved as sent, but this prompt difference does not meet the brief's instruction to ask the same question in both runs.

## Baseline versus guided comparison

The baseline and guided replies recommend the same three base-ranked cuisines, while the guided reply more clearly reflects the sensitivity result that only Biryani remains in the top three under all four weight sets.
Both replies treat the recommendations as candidates for validation and acknowledge that the synthetic, single-month data cannot establish incremental business impact.
Grounding makes the ranking and stability claims traceable, but the confidence labels still require human judgment and the unequal prompts limit the comparison.
