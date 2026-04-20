v=int(input("Enter number of vehicles"))
w=int(input("Enter number of wheels"))
# v=tw+fw 
# w=2tw+4fw
# tw=v-fw 
# w=2(v-fw)+(fw)...(4)
# 2v+2fw=w
fw=(w-2*v)/2
print("four:",fw)
print("two:",v-fw)