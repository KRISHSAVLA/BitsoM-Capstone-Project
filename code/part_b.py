import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")
import os
import pandas as pd
from helpers import fmt, welch_test
from part_a import clean_data

def main():
    os.makedirs("outputs", exist_ok=True)
    df, _ = clean_data()
    cuisine = pd.DataFrame({"restaurants":df.groupby("cuisine").restaurant_id.count(),"total_orders":df.groupby("cuisine").monthly_orders.sum(),"mean_orders":df.groupby("cuisine").monthly_orders.mean(),"mean_rating":df.groupby("cuisine").rating.mean()})
    cuisine = cuisine.sort_values("total_orders", ascending=False)
    cuisine.to_csv("outputs/part_b_cuisine_table.csv", index_label="cuisine", float_format="%.4f")
    tier = pd.DataFrame({"restaurants":df.groupby("price_tier").restaurant_id.count(),"total_orders":df.groupby("price_tier").monthly_orders.sum(),"mean_orders":df.groupby("price_tier").monthly_orders.mean()}).sort_values("mean_orders", ascending=False)
    tier.to_csv("outputs/part_b_tier_table.csv", index_label="price_tier", float_format="%.4f")
    df["cell"] = df["cuisine"] + " | " + df["price_tier"]
    cell = pd.DataFrame({"restaurants":df.groupby("cell").restaurant_id.count(),"mean_orders":df.groupby("cell").monthly_orders.mean()})
    cell = cell[cell.restaurants >= 10].sort_values("mean_orders", ascending=False)
    cell.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")
    by_mean = cuisine.sort_values("mean_orders", ascending=False)
    p = df[df.price_tier=="Premium"].monthly_orders
    m = df[df.price_tier=="Mid"].monthly_orders
    t1 = welch_test(p,m)
    pizza = df[df.cuisine=="Pizza"].monthly_orders
    mug = df[df.cuisine=="Mughlai"].monthly_orders
    t2 = welch_test(pizza,mug)
    r = {"top_cuisine_by_total_orders":cuisine.index[0],"top_cuisine_total_orders":int(cuisine.total_orders.iloc[0]),"top_cuisine_by_mean_orders":by_mean.index[0],"top_cuisine_mean_orders":float(by_mean.mean_orders.iloc[0]),"top_price_tier_by_mean_orders":tier.index[0],"mean_orders_Budget":float(tier.loc["Budget","mean_orders"]),"mean_orders_Mid":float(tier.loc["Mid","mean_orders"]),"mean_orders_Premium":float(tier.loc["Premium","mean_orders"]),"mean_orders_Luxe":float(tier.loc["Luxe","mean_orders"]),"cells_with_10_or_more":len(cell),"best_cell":cell.index[0],"best_cell_mean_orders":float(cell.mean_orders.iloc[0]),"test1_mean_a":t1[0],"test1_mean_b":t1[1],"test1_t":t1[2],"test1_df":t1[3],"test1_p_one_tail":t1[4],"test1_reject_h0":t1[4]<0.05,"test2_mean_a":t2[0],"test2_mean_b":t2[1],"test2_t":t2[2],"test2_df":t2[3],"test2_p_one_tail":t2[4],"test2_reject_h0":t2[4]<0.05}
    keys=list(r)
    open("outputs/part_b_results.txt","w").write("".join(f"{k} = {fmt(r[k])}\n" for k in keys))
if __name__=="__main__": main()
