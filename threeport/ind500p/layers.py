import pya
ly = pya.Layout()
ly.read("OctaDiffTap_0n50_ports.gds")
print("TOP:", [c.name for c in ly.top_cells()])
top = ly.top_cells()[0]
print("bbox um:", top.dbbox())
for li in ly.layer_indexes():
    info = ly.get_info(li)
    n = top.begin_shapes_rec(li)
    count = 0
    while not n.at_end():
        count += 1
        n.next()
    print("LAYER", info.layer, info.datatype, "shapes:", count)
