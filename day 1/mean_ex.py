# there are mean means average of number in 
# format of list tuple or any other
# the formula of mean is  = addition of all nums / len of all nums

Data = [10, 20, 30, 30, 40]
# c=0
# n=len(Data)
# for i in Data:
#     c+=i
# mean=c/n
# print("the mean of list is =",mean)

# ex 2 nd
myl=[2, 3, 4, 2, 5, 6, 3, 2, 4, 3]

def mean(a):
    sum=0
    l=len(a)
    for i in a:
        sum+=i
    mean=sum/l
    print("mean of the list is = ",mean)

mean(myl)
mean(Data)
