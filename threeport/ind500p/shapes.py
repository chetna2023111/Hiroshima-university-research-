import pya
ly = pya.Layout()
ly.read("OctaDiffTap_0n50_ports.gds")
top = ly.top_cells()[0]
for (l, d) in [(201,0),(202,0),(134,0),(126,0),(133,0),(8,0),(27,0)]:
    li = ly.find_layer(l, d)
    it = top.begin_shapes_rec(li)
    while not it.at_end():
        s = it.shape()
        b = s.bbox().transformed(it.trans())
        print("SHAPE", l, d, "bbox_um", round(b.left*ly.dbu,3), round(b.bottom*ly.dbu,3), round(b.right*ly.dbu,3), round(b.top*ly.dbu,3))
        it.next()
