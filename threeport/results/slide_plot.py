import numpy as np, skrf as rf, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 14})
runs = [("PDK reference (d88, w5)", "OctaDiffTap_d88_w5.s3p"), ("Generated layout (d60, w5, s4)", "OctaPCell_w5_s4_d60.s3p")]
fig, ax = plt.subplots(1, 2, figsize=(12, 4.6))
for label, fn in runs:
    n = rf.Network(fn)
    f = n.f; m = (f >= 1e9) & (f <= 70e9)
    Z = n.z
    Zd = Z[:, 0, 0] + Z[:, 1, 1] - Z[:, 0, 1] - Z[:, 1, 0]
    ax[0].plot(f[m] / 1e9, Zd.imag[m] / (2 * np.pi * f[m]) * 1e12, lw=2, label=label)
    ax[1].plot(f[m] / 1e9, Zd.imag[m] / Zd.real[m], lw=2, label=label)
ax[0].set_ylabel("Differential inductance (pH)"); ax[0].set_ylim(0, 1000)
ax[1].set_ylabel("Q factor"); ax[1].set_ylim(0, 25)
for a in ax:
    a.set_xlabel("Frequency (GHz)"); a.grid(alpha=0.4); a.legend(fontsize=11)
plt.tight_layout()
plt.savefig("slide_plot.png", dpi=200)
print("saved slide_plot.png")
