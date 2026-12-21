import sys
sys.path.insert(0, ".")

import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

TIER1 = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad"]

def clean_data():
    raw = load_csv("data/restaurants_raw.csv")
    dedup = drop_exact_duplicates(raw)
    duplicate_rows = len(raw) - len(dedup)
    blank_rating = int(dedup["rating"].isna().sum())
    impossible_rating = int((dedup["rating"] > 5).sum())
    impossible_price = int((dedup["price_for_two"] > 3000).sum())
    negative_orders = int((dedup["monthly_orders"] < 0).sum())
    distinct_city_before = count_distinct(dedup["city"])
    distinct_cuisine_before = count_distinct(dedup["cuisine"])
    def city_name(x):
        x = str(x).strip().lower()
        synonyms = {"bangalore":"Bengaluru", "new delhi":"Delhi", "bombay":"Mumbai", "calcutta":"Kolkata", "madras":"Chennai"}
        return synonyms.get(x, x.title())
    def cuisine_name(x):
        x = str(x).strip().lower().replace("-", " ")
        if x == "fastfood": x = "fast food"
        return x.title()
    def chain_flag(x):
        return 1 if str(x).strip().lower() in ["yes", "y"] else 0
    df = dedup.copy()
    df["city"] = df["city"].map(city_name)
    df["cuisine"] = df["cuisine"].map(cuisine_name)
    df["is_chain"] = df["is_chain"].map(chain_flag)
    distinct_city_after = count_distinct(df["city"])
    distinct_cuisine_after = count_distinct(df["cuisine"])
    med_rating = float(dedup.loc[dedup["rating"] <= 5, "rating"].median())
    med_price = float(dedup.loc[dedup["price_for_two"] <= 3000, "price_for_two"].median())
    med_orders = float(dedup.loc[dedup["monthly_orders"] >= 0, "monthly_orders"].median())
    df.loc[df["rating"] > 5, "rating"] = med_rating
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = med_price
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = med_orders
    mean_rating_observed = float(df["rating"].mean())
    df["rating"] = df["rating"].fillna(mean_rating_observed)
    tier2_rows = int((~df["city"].isin(TIER1)).sum())
    df = df[df["city"].isin(TIER1)].copy()
    def price_tier(x):
        if x < 300: return "Budget"
        if x < 600: return "Mid"
        if x < 1000: return "Premium"
        return "Luxe"
    df["price_tier"] = df["price_for_two"].map(price_tier)
    return df, {"raw_rows":len(raw),"duplicate_rows":duplicate_rows,"rows_after_dedupe":len(dedup),"blank_rating":blank_rating,
        "impossible_rating":impossible_rating,"impossible_price":impossible_price,"negative_orders":negative_orders,
        "distinct_city_spellings_before":distinct_city_before,"distinct_cuisine_spellings_before":distinct_cuisine_before,
        "distinct_city_after":distinct_city_after,"distinct_cuisine_after":distinct_cuisine_after,
        "median_valid_rating":med_rating,"median_valid_price":med_price,"median_valid_orders":med_orders,
        "mean_rating_observed":mean_rating_observed,"tier1_rows":len(df),"tier2_rows_excluded":tier2_rows,
        "chain_restaurants":int(df["is_chain"].sum()),"tier_Budget":int((df.price_tier=="Budget").sum()),
        "tier_Mid":int((df.price_tier=="Mid").sum()),"tier_Premium":int((df.price_tier=="Premium").sum()),
        "tier_Luxe":int((df.price_tier=="Luxe").sum()),"total_monthly_orders":int(df.monthly_orders.sum()),
        "mean_monthly_orders":float(df.monthly_orders.mean()),"mean_rating_clean":float(df.rating.mean()),
        "nonstandard_chain_spellings":int((~dedup["is_chain"].isin(["Yes","No"])).sum())}

def main():
    import os
    os.makedirs("outputs", exist_ok=True)
    df, r = clean_data()
    keys = ["raw_rows","duplicate_rows","rows_after_dedupe","blank_rating","impossible_rating","impossible_price","negative_orders","distinct_city_spellings_before","distinct_cuisine_spellings_before","distinct_city_after","distinct_cuisine_after","median_valid_rating","median_valid_price","median_valid_orders","mean_rating_observed","tier1_rows","tier2_rows_excluded","chain_restaurants","tier_Budget","tier_Mid","tier_Premium","tier_Luxe","total_monthly_orders","mean_monthly_orders","mean_rating_clean"]
    open("outputs/part_a_results.txt","w").write("".join(f"{k} = {fmt(r[k])}\n" for k in keys))
    raw = load_csv("data/restaurants_raw.csv")
    fp = f"restaurants_raw.csv rows = {len(raw)}\nsum of monthly_orders = {int(raw.monthly_orders.sum())}\nsum of price_for_two = {int(raw.price_for_two.sum())}\n"
    open("outputs/fingerprint.txt","w").write(fp)
    print(fp, end="")
if __name__ == "__main__": main()
