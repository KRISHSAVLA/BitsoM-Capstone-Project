# Data dictionary

| Table | Column | Meaning | Unit / allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| restaurants_raw.csv | restaurant_id | Unique listing identifier | Integer | Catalog Operations | Reused or missing identifiers could merge distinct listings or inflate counts. |
| restaurants_raw.csv | restaurant_name | Display name of listing | Text | Catalog Operations | Similar names may refer to separate outlets; name is not a reliable deduplication key. |
| restaurants_raw.csv | city | Listing city | City name | City Operations | 24 raw spellings after deduplication; inconsistent aliases/case/spacing standardised to 12 cities. |
| restaurants_raw.csv | cuisine | Main cuisine category | Cuisine label | Category Management | 21 raw spellings after deduplication; case, hyphen and spacing variants standardised to 12 cuisines. |
| restaurants_raw.csv | price_for_two | Typical spend for two | INR | Pricing & Category | 13 values above INR 3,000; replaced with the valid-value median INR 370.0000. |
| restaurants_raw.csv | rating | Average customer rating | 0–5 | Customer Experience | 109 blanks and 14 values above 5; impossible values replaced by valid median and blanks filled with observed mean. |
| restaurants_raw.csv | rating_count | Number of ratings behind average | Count | Customer Experience | Counts may be skewed by review solicitation or stale ratings; a mean rating without volume can mislead. |
| restaurants_raw.csv | monthly_orders | Orders received in one month | Orders / month | Category Growth Analytics | 13 negative values; replaced with valid-value median. A single month may be seasonal. |
| restaurants_raw.csv | is_chain | Chain membership flag | Yes / No | Key Accounts | 89 de-duplicated rows use values other than exactly Yes or No; yes/y mapped to 1 and other variants to 0. |
