# madian is the middle part of the list
myl=[2,4,6,8,10,12]
myl.sort()
l=len(myl)
if l%2==0:
    print((myl[l//2-1]+myl[l//2])/2)
else:
    print(myl[l//2])