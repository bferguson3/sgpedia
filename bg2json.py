import json 

f = open("all_bg.tsv", "r")
dat = f.read()
f.close()

ninpos=dat.split("\n")
i = 0
while i < len(ninpos):
    ninpos[i] = ninpos[i].split("\t")
    i += 1

# japanese, roma, english, type, cost, desc, tags
class Bg():
    def __init__(self):
        self.jp = ""
        self.roma = ""
        self.english = ""
        self.type = ""
        self.cost = ""
        self.desc = ""
        self.tags = []
    ###
###

backgrounds=[]

for n in ninpos:
    _n = Bg()
    _n.jp = n[0]
    _n.roma = n[1]
    _n.english = n[2]
    _n.type = n[3]
    _n.cost = n[4]
    _n.desc = n[5]
    _t = n[6].split(" ")
    _n.tags = _t
    backgrounds.append(_n)

outstr = "{\n\t\"jiten\":[\n"

i = 0
while i < len(backgrounds):
    outstr += json.dumps(backgrounds[i].__dict__) + ",\n"
    i += 1
outstr = outstr[:len(outstr)-2]
outstr += "\n\t]\n}"

print(outstr)