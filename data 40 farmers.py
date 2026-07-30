import pandas as pd 
import numpy as np
from scipy import stats 
import matplotlib.pyplot as plt
df=pd.read_csv(r"C:\Users\aditi\Downloads\data 40 farmers .csv")
print(df.head())
fert_a=df[df["Fertilizer"]=="A"]["Yield_q_ha"]
traditional = df[df["Fertilizer"]=="Traditional"]["Yield_q_ha"]
print(fert_a.head())
print(df.columns)
print("Mean A:", fert_a.mean())
print("Mean traditional:", traditional.mean())
print("Standard deviation A:", round(fert_a.std(),2))
print("Standard deviation traditional:", round(traditional.std(),2))
se_a=round(stats.sem(fert_a))
se_t=round(stats.sem(traditional))
print ("SE_A:", se_a)
print("SE_T:", se_t)
ci_a=stats.t.interval(0.95,
                     len(fert_a)-1,
loc=np.mean(fert_a),
scale=stats.sem(fert_a))
ci_t=stats.t.interval(0.95,
                      len(traditional)-1,
                      loc=np.mean(traditional),
                      scale=stats.sem(traditional))
print("CI_A:", ci_a)
print("CI_T:",ci_t)
t_stat,p_value=stats.ttest_ind(fert_a,traditional)
print("T Statistics:", t_stat)
print("p_value:", p_value)
means=[fert_a.mean(),traditional.mean()]
labels=["Fertilizer A","Traditional"]
plt.figure(figsize=(6,4))
plt.bar(labels,means)
plt.title("Average Yield")
plt.ylabel("yield(q/ha)")
plt.show()
means=[fert_a.mean(),traditional.mean()]
moe=[fert_a.mean()-ci_a[0],traditional.mean()-ci_t[0]]
plt.figure(figsize=(6,4))
plt.title("95% Confidence Interval")
plt.bar(["A","Traditional"],
        means,
      yerr=moe,
        capsize=8 )
plt.ylabel("Yield(q/h)")
plt.show()
if p_value < 0.05:
    print(
        "AI Insight: Fertilizer A significantly improves wheat yield compared to the traditional method."
    )
else:
    print(
        "AI Insight: No significant difference was found between the two fertilizers."
    )




