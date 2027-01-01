import pya
ly = pya.Layout()
ly.read("OctaDiffTap_0n50_ports.gds")
top = ly.top_cells()[0]
li = ly.find_layer(63, 0)
it = top.begin_shapes_rec(li)
while not it.at_end():
    s = it.shape()
    if s.is_text():
        t = s.text.transformed(it.trans())
        print("TEXT", repr(t.string), round(t.x*ly.dbu,3), round(t.y*ly.dbu,3))
    it.next()
for (l, d) in [(201,0),(202,0),(27,0)]:
    li = ly.find_layer(l, d)
    for s in top.shapes(li).each():
        print("KIND", l, "polygon" if s.is_polygon() else "path" if s.is_path() else "box" if s.is_box() else "other", s)
