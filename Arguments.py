#Arguments-> * is used to unpack the elements

'''a=[4,5,6,7,8,9]
print(a)
print(*a)'''

'''a=(4,5,6,7,8,9)
print(a)
print(*a)'''

'''a={4,5,6,7,8,9}
print(a)
print(*a)'''

'''a={"name":"pooja","year":2026}
print(a)
print(*a)'''

'''a="codegnan"
print(a)
print(*a)'''

'''a,b,c=2,3,4
print(a)
print(b)
print(c)'''

'''a,b,c=2,3,4,5,6,7,8,9,10
print(a)
print(b)
print(c)''' #Error


'''*a,b,c=2,3,4,5,6,7,8
print(*a)
print(b)
print(c)'''


'''a,b,c="codegnan"
print(a)
print(b)
print(c)'''  #Error


'''a,*b,c="codegnan"
print(a)
print(*b)
print(c)'''


#variable length arguments - these are automatically stores in tuple,and we use * arguments
# single star(*)-used and return datatype of tuple

'''def check(*a):
    print(a)
    print(type(a))
check()
check(3,4,5,6,7,8)
b=[3,4,5,6,7]
check(*b)
c={8,9,10}
check(*c)
d={"year":2026,"month":5}
check(*d)'''


'''def check1(*a):
    d=1
    print(a)
    print(type(a))
    for i in a:
        d=d+i
        print(d)
check1(1)
check1(2,3,4,5)
check1(2,4,5,3,2,3)
check1(1,3,4,5,2.3,4.5,"pooja")'''

'''def check1(*a):
    d=1#creating a variable
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float):
            d=d+i
            print(d)
check1()
check1(2,3,4,5)
check1(2,4,5.3,2.3)
check1(1,3,4,5,2.3,4.5,"mounika",6+9j,True,False)'''


#kwargs(**)
#double star(**)-uses and returns a datatype called dictonary.

'''def check2(**a):
    print(a)
    print(type(a))
    for i in a:
        print(i)
    for i in a.keys():
        print(i)
    for i in a:
        print(a[i])
    for i in a.values():
        print(i)
    for i in a:
        print(i,a[i])
    for i in a.items():
        print(i)
check2()
details={"names":["mounika","nidhi","ujwala"],
         "status":["p","p","a"]}
check2(**details)'''


#both * , ** usage:
'''def final(*a,**b):
    d=2#creating a variable
    print(a)
    print(b)
    print(type(a))
    print(type(b))
    for i in a:
        if type(i) in (int,float):
            d=d+i
            print(d)
    for i,j in b.items():
        print("key is ",i)
        print("value is ",j)
final()
data=(2,3,4.5,2.3,"python",5+9j,True,False)
final(*data)
details={"name":["mounika","nidhi","ujwala"],
         "status":["p","p","a"]}
final(**details)
final(*data,**details)'''



#task-Mark-analysis report
'''marks=[90,80,70,60,95]
totalstudents=len(marks)
highest=max(marks)
lowest=min(marks)
totalmarks=sum(marks)
average=totalmarks/totalstudents
print("Total Students:",totalstudents)
print("Highest Marks:",highest)
print("Lowest Marks:",lowest)
print("Total Marks:",totalmarks)
print("Average:",average)'''












