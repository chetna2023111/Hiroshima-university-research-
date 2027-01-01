import os, pya
w = float(os.environ.get("W", "5")); s = float(os.environ.get("S", "4"))
d = float(os.environ.get("D", "60")); n = int(os.environ.get("N", "2"))
out = os.environ.get("OUT", "inductor3_gen.gds")
ly = pya.Layout(); ly.dbu = 0.001; ly.technology_name = "sg13g2"
u = lambda x: int(round(x / ly.dbu))
pc = ly.create_cell("inductor3", "SG13_dev", {"w": "%gu" % w, "s": "%gu" % s, "d": "%gu" % d, "nr_r": n})
pa = pc.pcell_parameters_by_name()
print("GEN3 readback d=%s Dmin=%s" % (pa.get("d"), pa.get("Dmin")))
top = ly.create_cell("TOP_N%d_w%g_s%g_d%g" % (n, w, s, d))
pidx = pc.cell_index()
top.insert(pya.CellInstArray(pidx, pya.Trans()))
top.flatten(True)
if ly.is_valid_cell_index(pidx):
    ly.delete_cell(pidx)
reg = lambda l, dt: pya.Region(top.begin_shapes_rec(ly.layer(l, dt)))
tm1, tm2 = reg(126, 0), reg(134, 0)
bb = (tm1 + tm2).bbox()
ybot = bb.bottom
strip = pya.Region(pya.Box(bb.left - 1000, ybot, bb.right + 1000, ybot + u(0.5)))
legs1 = sorted([p.bbox() for p in (tm1 & strip).merged().each()], key=lambda b: b.left)
legs2 = sorted([p.bbox() for p in (tm2 & strip).merged().each()], key=lambda b: b.left)
f = lambda b: (round(b.left * ly.dbu, 3), round(b.right * ly.dbu, 3))
print("GEN3 bottom y=%.3f  TM1 legs %s  TM2 legs %s" % (ybot * ly.dbu, [f(b) for b in legs1], [f(b) for b in legs2]))
if len(legs1) != 2 or len(legs2) != 1:
    print("GEN3 WARNING: expected 2 TM1 legs and 1 TM2 leg - not writing a file")
else:
    for k, b in enumerate(legs1 + legs2):
        top.shapes(ly.layer(201 + k, 0)).insert(pya.Box(b.left, ybot, b.right, ybot))
    top.shapes(ly.layer(8, 0)).insert(pya.Box(bb.left - u(42), ybot, bb.right + u(42), bb.top + u(42)))
    ly.write(out)
    b2 = tm2.bbox()
    print("GEN3 outer TM2 size %.2f x %.2f um" % (b2.width() * ly.dbu, b2.height() * ly.dbu))
    print("GEN3 cells:", [c.name for c in ly.each_cell()], " written:", out)
if len(legs1) == 2 and len(legs2) == 1:
    exp = d + 2 * (n * w + (n - 1) * s)
    got = tm2.bbox().width() * ly.dbu
    print("GEN3 CHECK size expected %.2f got %.2f %s" % (exp, got, "OK" if abs(exp - got) < 0.5 else "MISMATCH"))
if len(legs1) == 2 and len(legs2) == 1:
    exp = d + 2 * (n * w + (n - 1) * s)
    got = tm2.bbox().width() * ly.dbu
    print("GEN3 CHECK size expected %.2f got %.2f %s" % (exp, got, "OK" if abs(exp - got) < 0.5 else "MISMATCH"))
