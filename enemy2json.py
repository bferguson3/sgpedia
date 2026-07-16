import json,sys

f = open(sys.argv[1], "r")
dat = f.read()
f.close()

enemies=dat.split("\n")
i = 0
while i < len(enemies):
    enemies[i] = enemies[i].split("\t")
    i += 1

# japanese, roma, english, type, cost, desc, tags
class Nme():
    def __init__(self):
        self.rank = ""
        self.jp = ""
        self.english = ""
        self.type = ""
        self.lp = ""
        self.ninpo = []
        self.skills = ""
        self.note = ""
        self.tools = []
        self.tags = []
    ###
###

all_enemies=[]

for n in enemies:
    _n = Nme()
    _n.rank = n[0]
    _n.jp = n[1]
    _n.english = n[2]
    _n.type = n[3]
    _n.lp = n[4]
    _p = n[5].split(",")
    _n.ninpo = _p
    _n.skills = n[6]
    #print(_n.skills)
    _n.note = n[7]
    _t = n[8].split(",")
    _n.tools = _t
    _t = n[9].split(" ")
    _n.tags = _t
    all_enemies.append(_n)

outstr = "{\n\t\"jiten\":[\n"

i = 0
while i < len(all_enemies):
#    if all_enemies[i].english == "Ninja Fox":
#        print(all_enemies[i].ninpo)
    outstr += json.dumps(all_enemies[i].__dict__) + ",\n"
    i += 1
outstr = outstr[:len(outstr)-2]
outstr += "\n\t]\n}"

print(outstr)