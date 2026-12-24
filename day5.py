# tuple=("name:","varshi","age",21)
# print(tuple)

# a=("name")
# b=("age")
# c=("clg")
# print(a)
# print(b)
# print(c)

# cars=("BMW","kia","thar")
# print(cars[0])
# print(cars[1])
# print(cars[2])
# print(type(cars))

############# repation ############
# a= (10,20,30)
# print(a*3)

############ concatination ##############
# a=(10,20,30,40)
# b=(50,60,70,80)
# tuple=a+b
# print(tuple)

# cars=("Bmw","kia","thar","honda")
# for car in cars:
#     print(car)

######################  sets ##############
# student={"varshi","ravi","ravi","varshi",'ramesh'}
# print(student)

# student={"varshi","ravi","ravi","varshi",'ramesh'}
# student.add("lallitha")
# print(student)

# a={}
# print(type(a))
# b=set()
# print(type(b))
# a={10,20,30,40,50}
# b={10,78,40,45}
# result=a.union(b)
# print(result)
# print(a|b)
# print(a&b)

# a={10,20,30,40,50}
# b={10,78,40,45}
# result=b.difference(a)
# print(result)
# # print(a-b)

################### Dict#################
# student={
#     "name":"rahul",
#     "age":25,
#     "marks":98
# }
# for key,value in student.items():
#     print(key,":",value)

# student={
#     "name":"rahul",
#     "age":25,
#     "marks":98,
#     "course":"python"
# }
# student["course"]="pyton"
# print(student)


# for num in range(150, 501):
#     count = 0

#     for i in range(1, num + 1):
#         if num % i == 0:
#             count += 1

#     if count == 2:
#         print(num, end=" ")


for i in range(1,6):
    for j in range(1,6-i):
        print(" ",end=" ")
    for j in range(1,2*i):
        print("A",end=" ")
    print()
for i in range(1,4):
    print("    A     A     ")
print("A A A A A A A A A A)

for i in range(1,7):
    for j in range(1,4):
        print(" ",end="")
        if j==1 or i==5 or j==3 and (j==2 and i==6):
            print("v",end=" ")
        else:
            print(" ",end=" ")
    print()

