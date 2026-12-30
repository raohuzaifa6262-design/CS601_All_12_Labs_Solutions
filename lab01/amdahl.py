import csv, math
import matplotlib.pyplot as plt
serial_fraction = 0.10
cores = [1, 2, 4, 8, 16]
speedups = [1 / (serial_fraction + (1-serial_fraction)/p) for p in cores]
with open("amdahl.csv", "w", newline="") as f:
    w=csv.writer(f); w.writerow(["cores","predicted_speedup"])
    w.writerows(zip(cores,speedups))
plt.plot(cores,speedups,"o-",label=f"serial fraction={serial_fraction}")
plt.plot(cores,cores,"--",label="ideal")
plt.xlabel("Number of processors"); plt.ylabel("Predicted speed-up")
plt.grid(True); plt.legend(); plt.tight_layout(); plt.savefig("amdahl.png",dpi=160)
print(list(zip(cores,[round(x,3) for x in speedups])))
