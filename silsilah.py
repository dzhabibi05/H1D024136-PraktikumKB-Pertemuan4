#FAKTA parent (orang tua)
data_parent = [
    ("alya", "bima"),
    ("alya", "satria"),
    ("bima", "david"),
    ("bima", "emma"),
    ("satria", "yunita"),
    ("satria","grace")
]

#ATURAN Sibling (Saudara Kandung)
def get_siblings(target):
    parents = [p for p, c in data_parent if c == target]
    siblings = set ()
    for p in parents:
        children = [c for parent, c in data_parent if parent == p and c != target]
        siblings.update(children)
    return list(siblings)

#ATURAN Grandparent (kakek/nenek)
#X adalah kakek/nenek Y jika X orang tua Z, dan Z orang tua Y [cite: 135, 137]
def get_grandparents(target_cucu):
    result = []
    #cari orang tua dari si cucu
    parents = [p for p, c in data_parent if c == target_cucu]
    for p in parents:
        #cari orang tua dari si orang tua (kakek/nenek)
        grandparents = [gp for gp, child in data_parent if child == p]
        result.extend(grandparents)
    return result

#Uji coba query
print(f"Saudara Bima: {get_siblings('bima')}")
print(f"kakek/nenek emma: {get_grandparents('emma')}")