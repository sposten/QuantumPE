import numpy as np
import matplotlib.pyplot as plt

data = np.load("wavepacket_snapshots.npz")
x, V = data["x"], data["V"]
fig, axes = plt.subplots(4, 1, figsize=(6.5, 5), sharex=True)
for ax, key in zip(axes, ["t0", "t25", "t50", "t75"]):
    p = np.abs(data[key]) ** 2
    ax.plot(x, p, label=key)
    ax.fill_between(x, 0, V * p.max(), color="gray", alpha=0.5)
    ax.legend(loc="upper left")
axes[-1].set_xlim(-80, 80)
fig.savefig("tunneling.png", dpi=150)
print("saved tunneling.png")
