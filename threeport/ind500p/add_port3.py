import pya
ly = pya.Layout()
ly.read("OctaDiffTap_0n50_ports.gds")
top = ly.top_cells()[0]
reg = pya.Region(top.begin_shapes_rec(ly.find_layer(134, 0)))
probe = pya.Region(pya.Box(41300, -42000, 46700, -41000))
print("CHECK TopMetal2 overlap at LC (expect 5.4 um2):", (reg & probe).area() * ly.dbu * ly.dbu)
top.shapes(ly.layer(203, 0)).insert(pya.Box(41300, -42000, 46700, -42000))
ly.write("OctaDiffTap_3port.gds")
print("CHECK written")
