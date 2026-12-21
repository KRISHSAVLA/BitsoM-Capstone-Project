# Swiggy Restaurant Catalog Decision Pack

**BITSoM Business Analytics with Gen & Agentic AI capstone**  
**Question:** Which cuisines and price tiers drive orders, and which three cuisines deserve more catalog investment?

> **Data limitation:** This project uses a deterministic synthetic dataset supplied in the brief. It contains no real Swiggy records and must not be interpreted as Swiggy's actual business performance.

## What is included

- `generate_data.py` — the supplied data generator, unchanged.
- `helpers.py` — the supplied helper functions, unchanged.
- `code/` — reproducible Part A, B and C analysis scripts.
- `outputs/` — fingerprint, result files and CSV tables.
- `docs/` — KPI tree, data dictionary, findings, chart specification and executive memo.
- `agent/` — agent specification, grounding pack, two chat runs and verification log.

## Reproduce the analysis

Use Python 3.9+ and install the packages listed in `requirements.txt`. Run every command from the repository root, in this order:

```bash
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

The scripts regenerate `data/restaurants_raw.csv` and all committed output files. The generated `data/` folder is intentionally not part of the repository.

## Data fingerprint

```text
restaurants_raw.csv rows = 1665
sum of monthly_orders = 538485
sum of price_for_two = 800700
```

## Cleaning decisions

1. Exact duplicate rows are removed, keeping the first, because they would double-count the same record; blank ratings are retained for transparent imputation rather than dropping otherwise usable listings.
2. Blank and impossible values are counted before replacement so the original data-quality burden remains measurable.
3. City and cuisine labels are standardised to combine spelling variants that refer to the same category; chain flags are normalised to a binary indicator.
4. Impossible ratings, prices and order counts are replaced with medians of valid values calculated on the de-duplicated all-city table before any replacement; blank ratings are filled with the mean of non-blank ratings calculated after impossible-rating replacement and before filling blanks.
5. Tier-2 cities are excluded because the brief defines the decision scope as eight Tier-1 cities.
6. Price tiers use the exact cut-offs in the brief so the tables and tests are reproducible.

## Key findings

- Tier-1 listings: 1,257; total monthly orders: 480,255.
- North Indian has the highest total monthly orders (97,609); Biryani has the highest mean orders per listing (590.3534).
- Mid is the leading price tier by mean orders (433.1409); Biryani | Mid is the strongest eligible cell (627.2469).
- The base investment score ranks Biryani, South Indian and Mughlai; only Biryani remains in the top three under all alternative weight sets.

## AI assistance disclosure

An AI assistant helped draft and debug the Python analysis scripts and documentation. The data generator and helper file were copied verbatim from the supplied brief. The author remains responsible for checking the code, rerunning it, understanding every line and verifying every reported number.

## Part D evidence status

The agent specification and grounding pack are prepared, and `agent/baseline_run.md` and `agent/run_1.md` contain the user-provided transcripts. `agent/verification_log.md` checks the guided reply against the project outputs and records two limitations: the baseline and guided prompts differ, and qualitative confidence labels are not calculated confidence estimates.
