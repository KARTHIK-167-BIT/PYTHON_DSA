# #Butterflyy
# n=4
# for i in range(n):
#    m="* "*(i+1)
#    print(m)


rows=4
for i in range(1,rows+1):
   #Right angle 
   for j in range(i):
      print("*",end=" ")
   #space between
   for j in range(2*(rows-i)):
      print(" ",end=" ")
  # mirror of right angle
   for i in range(i):
      print("*",end=" ")
   print()
   # #mirror of space between
   # for i in range(2*i):
   #    print("*",end=" ")
   # print()
n=4
for i in range(n,0,-1):
   m="* "*(i)
   print(m)
