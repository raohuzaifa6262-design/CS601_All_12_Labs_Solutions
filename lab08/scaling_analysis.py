import argparse, pandas as pd, matplotlib.pyplot as plt
p=argparse.ArgumentParser()
p.add_argument("csv",nargs="?",default="scaling.csv")
a=p.parse_args()
df=pd.read_csv(a.csv)
if not {"p","time"}.issubset(df.columns): raise ValueError("CSV must contain p,time")
t1=float(df.loc[df.p==df.p.min(),"time"].iloc[0])
df["speedup"]=t1/df.time
df["efficiency"]=df.speedup/df.p
df["karp_flatt"]=(1/df.speedup-1/df.p)/(1-1/df.p)
df.loc[df.p==1,"karp_flatt"]=0
print(df.round(4).to_string(index=False))
ax=df.plot(x="p",y="speedup",marker="o",title="Strong scaling")
ax.set_ylabel("Speed-up"); ax.set_xlabel("Processes"); ax.grid(True)
plt.tight_layout(); plt.savefig("speedup.png",dpi=160)
ax=df.plot(x="p",y="efficiency",marker="o",title="Parallel efficiency")
ax.set_ylabel("Efficiency"); ax.set_xlabel("Processes"); ax.grid(True)
plt.tight_layout(); plt.savefig("efficiency.png",dpi=160)
