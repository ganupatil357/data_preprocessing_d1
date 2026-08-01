# it counts the repeted value more than 1
c=0
myl=[1,2,3,4,3,2,5.6,3,1]
for i in myl:
    mode=myl.count(i)
    if mode>1:
        print([i])
        
