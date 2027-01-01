import glob, os, re
import numpy as np
import skrf as rf
RES = "/foss/designs/threeport/results"
files = sorted(glob.glob(RES + "/OctaPCell_w*_s*_d*.s3p"))
if not files:
    raise SystemExit("no .s3p files found in " + RES)
os.makedirs(RES + "/csv", exist_ok=True)
rows = []
for fn in files:
    m = re.search(r"_w([\d.]+)_s([\d.]+)_d([\d.]+)\.s3p$", fn)
    w, s, d = [float(x) for x in m.groups()]
    n = rf.Network(fn)
    keep = (n.f >= 1e9 - 1) & (n.f <= 70e9 + 1)
    f, S = n.f[keep], n.s[keep]
    recip = max(np.max(abs(S[:, i, j] - S[:, j, i])) for i in range(3) for j in range(i + 1, 3))
    smax = np.max(np.linalg.svd(S, compute_uv=False))
    print("w=%g d=%g  points=%d  reciprocity err=%.2e  max sing. value=%.4f" % (w, d, len(f), recip, smax))
    cols, head = [f / 1e9], ["freq_GHz"]
    for (i, j) in [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]:
        cols += [S[:, i, j].real, S[:, i, j].imag]
        head += ["ReS%d%d" % (i + 1, j + 1), "ImS%d%d" % (i + 1, j + 1)]
    name = os.path.basename(fn)[:-4]
    np.savetxt("%s/csv/%s.csv" % (RES, name), np.column_stack(cols), delimiter=",", header=",".join(head), comments="")
    rows.append((w, s, d, f, S))
rows.sort(key=lambda r: (r[0], r[2]))
fgrid = rows[0][3]
for r in rows:
    assert len(r[3]) == len(fgrid) and np.allclose(r[3], fgrid), "frequency grids differ"
W = np.array([r[0] for r in rows])
SP = np.array([r[1] for r in rows])
D = np.array([r[2] for r in rows])
np.savez(RES + "/svd_dataset_3port.npz", w=W, s=SP, d=D, freq=fgrid, S=np.array([r[4] for r in rows]), is_test=(D >= 80))
print("saved", len(rows), "geometries,", len(fgrid), "frequency points -> svd_dataset_3port.npz")
