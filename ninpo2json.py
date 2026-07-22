import json 

f = open("gedoyomaweapons.tsv", "r")
dat = f.read()
f.close()

ninpos=dat.split("\n")
i = 0
while i < len(ninpos):
    ninpos[i] = ninpos[i].split("\t")
    i += 1

# japanese, roma, english, skill, cost, range, type, desc 
class Nin():
    def __init__(self):
        self.jp = ""
        self.roma = ""
        self.english = ""
        self.skill = ""
        self.cost = ""
        self.range = ""
        self.type = ""
        self.desc = ""
        self.tags = []
    ###
###

ninpo_classes=[]

for n in ninpos:
    _n = Nin()
    _n.jp = n[0]
    _n.roma = n[1]
    _n.english = n[2]
    _n.skill = n[3]
    _n.cost = n[4]
    _n.range = n[5]
    _n.type = n[6]
    _n.desc = n[7]
    _t = n[8].split(" ")
    _n.tags = _t
    ninpo_classes.append(_n)

outstr = "{\n\t\"jiten\":[\n"

i = 0
while i < len(ninpo_classes):
    outstr += json.dumps(ninpo_classes[i].__dict__) + ",\n"
    i += 1
outstr = outstr[:len(outstr)-2]
outstr += "\n\t]\n}"

print(outstr)