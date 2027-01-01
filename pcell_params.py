import pya
lib = pya.Library.library_by_name("SG13_dev")
for cell in ["inductor3", "inductor2"]:
    decl = lib.layout().pcell_declaration(cell)
    print("PCELL", cell)
    for p in decl.get_parameters():
        print("PARAM", cell, p.name, "| type", p.type, "| default", p.default, "|", p.description)
