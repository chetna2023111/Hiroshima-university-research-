import pya
for d in ["30u", "40u", "50u"]:
    ly = pya.Layout()
    ly.technology_name = "sg13g2"
    c = ly.create_cell("inductor3", "SG13_dev", {"w": "5u", "s": "4u", "d": d, "nr_r": 2})
    b = c.dbbox()
    print("GEN d=%s bbox_um %.3f %.3f %.3f %.3f  size %.3f x %.3f" % (d, b.left, b.bottom, b.right, b.top, b.width(), b.height()))
    if d == "40u":
        for li in ly.layer_indexes():
            info = ly.get_info(li)
            n = sum(1 for _ in c.begin_shapes_rec(li).each())
            print("GENLAYER", info.layer, info.datatype, n)
        li = ly.find_layer(63, 0)
        if li is not None:
            for s in c.shapes(li).each():
                if s.is_text():
                    print("GENTEXT", s.text.string, round(s.text.x*ly.dbu, 3), round(s.text.y*ly.dbu, 3))
        ly.write("inductor3_test_d40.gds")
