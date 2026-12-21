import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")
import os
import pandas as pd
from helpers import fmt
from part_a import clean_data

def main():
    os.makedirs("outputs", exist_ok=True)
    df,_=clean_data()
    cuisine=pd.DataFrame({"restaurants":df.groupby("cuisine").restaurant_id.count(),"mean_orders":df.groupby("cuisine").monthly_orders.mean(),"mean_rating":df.groupby("cuisine").rating.mean()})
    z=pd.DataFrame(index=cuisine.index)
    z["z_mean_orders"]=(cuisine.mean_orders-cuisine.mean_orders.mean())/cuisine.mean_orders.std()
    z["z_mean_rating"]=(cuisine.mean_rating-cuisine.mean_rating.mean())/cuisine.mean_rating.std()
    z["z_restaurants"]=(cuisine.restaurants-cuisine.restaurants.mean())/cuisine.restaurants.std()
    z["score"]=0.50*z.z_mean_orders+0.30*z.z_mean_rating-0.20*z.z_restaurants
    z=z.sort_values("score",ascending=False)
    z.to_csv("outputs/part_c_scores.csv",index_label="cuisine",float_format="%.4f")
    base=list(z.head(3).index)
    weights={"demand":(0.70,0.20,-0.10),"quality":(0.30,0.50,-0.20),"headroom":(0.40,0.20,-0.40)}
    alt={}
    for name,(a,b,c) in weights.items():
        s=a*z.z_mean_orders+b*z.z_mean_rating+c*z.z_restaurants
        alt[name]=list(s.sort_values(ascending=False).head(3).index)
    stable=[x for x in base if all(x in v for v in alt.values())]
    r={"pick_1":base[0],"pick_2":base[1],"pick_3":base[2],"pick_1_score":float(z.score.iloc[0]),"pick_2_score":float(z.score.iloc[1]),"pick_3_score":float(z.score.iloc[2]),"top3_demand":"; ".join(alt["demand"]),"top3_quality":"; ".join(alt["quality"]),"top3_headroom":"; ".join(alt["headroom"]),"stable_in_all_four":"; ".join(stable) if stable else "none","count_stable_in_all_four":len(stable)}
    open("outputs/part_c_results.txt","w").write("".join(f"{k} = {fmt(v)}\n" for k,v in r.items()))
if __name__=="__main__": main()
