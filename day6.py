############## tpo sir#################
# for i in range(1,6):
#     for j in range(1,6-i):
#         print(" ",end=" ")
#     for j in range(1,2*i):
#         print("A",end=" ")
#     print()
# for i in range(1,4):
#     print("    A     A     ")
# print("A A A A A A A A A")




# def greet(name="varshi"):
#     print("hello",name)
# greet()
# greet("ramesh")
# greet("keerthi")

# def greet(name,age,marks):
#     print("Name:",name)
#     print("Age:",age)
#     print("Marks:",marks)
# greet(marks=90,age=23,name="varshi")

# def add(a,b,c):
#     print(a+b+c)
# add(19,30,25)

# def add(*args):
#     print(args)
# add(19,30,25)

# def add(*num):
#     print(num[2])
#     print(num[1])
#     print(num[0])
# add(19,20,25)

# def avg(*marks):
#     total = 0
#     for i in marks:
#         total += i
#     avg=total/len(i)
#     return average
# print("average:",avg(80,90,95,76,86))

# def student(**kwargs):
#     print('name:',kwargs["name"])
#     print("age:",kwargs["age"])
#     print("course:",kwargs["course"])
# student(name='rahul',age= 25,course="python")

# def student(**kwargs):
#     for key,values in (kwargs.items()):
#         print(key,":",values)
# student(name='rahul',age= 25,course="python")


################# shoping bill #############
# def bill(**kwargs):
#     total = 0
#     for key,values in (kwargs.items()):
#         print(key,":",values)
#         total += values
#     print("total",total)
# bill(laptop=29,computer=24,keybord=89)


# def sqrt(num):
#     return num*num
# print(sqrt(5))

# sqrt=lambda num:num*num
# print(sqrt(5))

# add=lambda num1,num2:num1+num2
# print(add(2,7))

# check = lambda num:"Even" if num % 2==0 else "Odd"
# print(check(10))
# print(check(5))

# greater=lambda x,y:x<y
# print("the number is greater:" ,greater(2,7))

# check = lambda num1,num2:"greater" if num1<num2 else "smaller"
# print(check(10,6))
# print(check(5,7))

# largest=lambda a,b: a if a>b else b
# print(largest(50,20))

 # num=[10,20,30,50]
# result=[]
# for num in num:
#      result.append(num+4)
# print(result)

# number=[10,20,40,50,]
# result=list(map(lambda x:x +5, number))
# print(result) 

# names=["rahul","arun","priya"]
# marks=[35,67,48]
# age=[32,21,43]
# for name,age,marks in zip(names,age,marks):
#     print(name,age,marks)
# x=100
# def display():
#     y=200
#     print(x)
#     print(y)
# display()
# print(x)

# x=100
# def display():
#     y=200
#     print(x)
#     print(y)
# display()
# print(x)

