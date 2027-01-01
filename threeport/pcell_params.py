import pya
lib = None
for lid in pya.Library.library_ids():
    l = pya.Library.library_by_id(lid)
    print("LIBINFO", lid, l.name(), l.technologies())
    if l.name() == "SG13_dev":
        lib = l
for cell in ["inductor3", "inductor2"]:
    decl = lib.layout().pcell_declaration(cell)
    print("PCELL", cell, decl)
    if decl is None:
        continue
    for p in decl.get_parameters():
        print("PARAM", cell, p.name, "| type", p.type, "| default", p.default, "|", p.description)
