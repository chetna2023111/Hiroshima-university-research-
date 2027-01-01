import pya
def box_of(c, ly, l, d):
    li = ly.find_layer(l, d)
    if li is None:
        return None
    r = pya.Region(c.begin_shapes_rec(li))
    if r.is_empty():
        return None
    b = r.bbox()
    return (round(b.left*ly.dbu, 2), round(b.bottom*ly.dbu, 2), round(b.right*ly.dbu, 2), round(b.top*ly.dbu, 2))
runs = [("default", {}),
        ("d=30u", {"w": "5u", "s": "4u", "d": "30u", "nr_r": 2}),
        ("d=60u", {"w": "5u", "s": "4u", "d": "60u", "nr_r": 2}),
        ("d=60e-6", {"w": "5u", "s": "4u", "d": "60e-6", "nr_r": 2}),
        ("d=60.0", {"w": "5u", "s": "4u", "d": 60.0e-6, "nr_r": 2})]
for name, p in runs:
    ly = pya.Layout()
    ly.technology_name = "sg13g2"
    c = ly.create_cell("inductor3", "SG13_dev", p)
    pa = c.pcell_parameters_by_name()
    print("GEN2", name, "readback w=%s s=%s d=%s nr_r=%s" % (pa.get("w"), pa.get("s"), pa.get("d"), pa.get("nr_r")))
    print("GEN2   TM2 134/0 bbox", box_of(c, ly, 134, 0), " TM1 126/0 bbox", box_of(c, ly, 126, 0))
    print("GEN2   pins 134/2", box_of(c, ly, 134, 2), " pins 126/2", box_of(c, ly, 126, 2))
