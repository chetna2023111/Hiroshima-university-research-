import numpy as np, skrf as rf
n = rf.Network("output/openEMS_500pH_3port_data/openEMS_500pH_3port.s3p")
f, S, Z = n.f, n.s, n.z
print("freq points:", len(f), " f0 =", f[0], " fmax =", f[-1])
# ports 1,2 with the centre tap (port 3) open = top-left 2x2 block of Z
Zd = Z[:,0,0] + Z[:,1,1] - Z[:,0,1] - Z[:,1,0]
L = Zd.imag / (2*np.pi*np.where(f>0, f, np.nan))
Q = Zd.imag / Zd.real
for t in [1e9, 5e9, 10e9, 20e9, 45e9, 80e9]:
    i = np.argmin(abs(f-t))
    print("f=%.2f GHz  Ldiff=%.1f pH  Q=%.1f" % (f[i]/1e9, L[i]*1e12, Q[i]))
print("max |S12-S21|:", np.max(abs(S[:,0,1]-S[:,1,0])))
print("max |S13-S31|:", np.max(abs(S[:,0,2]-S[:,2,0])))
print("max |S11-S22|:", np.max(abs(S[:,0,0]-S[:,1,1])))
print("max |S13-S23|:", np.max(abs(S[:,0,2]-S[:,1,2])))
print("max singular value of S (should be <= 1):", np.max(np.linalg.svd(S, compute_uv=False)))
