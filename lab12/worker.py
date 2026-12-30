from dask.distributed import Client
import dask.dataframe as dd
import os
client=Client(os.getenv("DASK_SCHEDULER","tcp://localhost:8786"))
path=os.getenv("WEATHER_PATH","data/weather.csv")
df=dd.read_csv(path,assume_missing=True,parse_dates=["date"])
df["gdd"]=((df["tmax"]+df["tmin"])/2-5).clip(lower=0)
monthly=df.groupby(["district",df.date.dt.month])["gdd"].sum().compute()
print(monthly.head(20))
os.makedirs("out",exist_ok=True)
monthly.to_csv("out/monthly_gdd.csv")
print("Dashboard:",client.dashboard_link)
client.close()
