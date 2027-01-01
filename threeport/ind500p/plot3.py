import numpy as np, skrf as rf, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
n = rf.Network("output/openEMS_500pH_3port_data/openEMS_500pH_3port.s3p")
f = n.f/1e9
fig, ax = plt.subplots(1, 2, figsize=(12, 4))
for i, j in [(0,0),(1,0),(2,0),(2,2)]:
    ax[0].plot(f, 20*np.log10(abs(n.s[:,i,j])), label="S%d%d" % (i+1, j+1))
ax[0].set_xlabel("GHz"); ax[0].set_ylabel("dB"); ax[0].legend(); ax[0].grid()
Z = n.z
Zd = Z[:,0,0]+Z[:,1,1]-Z[:,0,1]-Z[:,1,0]
ax[1].plot(f[1:], Zd.imag[1:]/(2*np.pi*n.f[1:])*1e12)
ax[1].set_ylim(0, 1000); ax[1].set_xlabel("GHz"); ax[1].set_ylabel("Ldiff (pH)"); ax[1].grid()
plt.savefig("/foss/designs/threeport/results/s3p_plot.png", dpi=120)
