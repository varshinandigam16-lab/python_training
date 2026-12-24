# ################ tpo sir #################
# # for i in range(6,0,-1):
# #     for j in range(i):
# #         print(chr(65+j),end=" ")
# #     print()

# # for i in range(4):
# #     print("python "*4)
# # print()

# ####################### class######################

# # name=["varshi","rama","lalitha","prassu"]
# # print(name)

# # name=["varshi",24,"raji",40]
# # student=["lalli",38,"lalli",39]
# # a=name+student
# # print(a)
# # print(student)
# # print(student[0])
# # print(student[-1])
# # print(name[2])
# # name.insert(2,77)

# # name=["varshi",69,"baby",20]
# # print(name[2]*5)

# # name=["varshi","ramesh","keerthi"]
# # nums=[21,29,18]
# # mil=name+nums
# # print(mil)
# # nums.append(24)
# # print(nums)
# # name.insert(2,"raji")
# # print(name)
# # del nums[2:]
# # print(nums)

# # number=[10,20,30,40,50]
# # # print(number[:1])
# # # print(number[::1])
# # # print(number[:-1])
# # # print(number[::-1])
# # # print(number[::2])
# # print(number[::-3])
# # print(number[2:5])
# # print(number[3:])
# # print(number[-3:])
# # print(number[-1:])

# # name=["varshi","raji","konda"]
# # new_name=["keerthi","ramesh"]+name
# # print(new_name)

# # name = ['varshi','ramesh','raji']
# # name[1:]= ["keerthi","konda"]
# # print(name)

# # fruit=['apple','banana','cherry']
# # for i in range(len(fruit)):
# #     fruit[i]=input("enter number of friut:")
# #     print(fruit)


# # friut=["apple","banana","pine"]
# # del(friut[2])
# # print(friut)
# # friut.clear()
# # print(friut)

# # num=[2,4,5,7,9,1]
# # num.append(9)
# # print(num)

# # num=[2,3,4,5,6]
# # num.insert(0,2)
# # print(num)

# # num=[2,3,4,5,6]
# # num.extend([40,50,60])
# # print(num)

# # name=['varshu',"ramedh","raji"]
# # name.extend(['reshma','kari'])
# # print(name)

# # num=[2,3,4,5,6]
# # num.remove(4)
# # print(num)

# # num=[2,3,4,5,6]
# # x=num.pop(1)
# # print("pop:",x)
# # print(num)

# # num=["v","a","r","s","h","i"]
# # num.sort(reverse=True)
# # print(num)

# # name=["varshi","ramesh","keerthi"]
# # nam.sort()
# # print(nam)

# # number=[0,2,3,4,5]
# # for i in range(len(number)):
# #     print(number[i])

# # number=[1,2,3,4,56,]
# # i=0
# # while i < len(number):
# #     print(number[i])
# #     i += 1

# # num=[10,20,30,40]
# # total = 0
# # for num in num:
# #     total=total+num
# # print("total,",total)

# # num=[2,5,8,9,4]
# # total=0
# # for i in num:
# #     t=total*num
# # print("multiple:",t)

# # for i in range(1,8):
# #     for j in range(1,5):
# #         if i==1 or i==4 or i==7 or (j==1 and i<=4) or (j==4 and i>4):
# #             print("s",end=" ")
# #         else:
# #             print(" ",end=" ")
# #     print()

# # num=[3,5,6,3,7,9]
# # print(max(num))

# numbers = [10,30,26,49,100]
# smallest=numbers[0]
# for num in numbers:
#     if num < smallest:
#         smallest = num
# print("smallest:",smallest)

# ############### left angle triangle ############
# # s = input()
# # for i in range(1,len(s)+1):
# #     for j in range(0,i):
# #         print(s[j],end=" ")
# #     print()

# # student =[
# #     ["varshi",39,40],
# #     ["raji",49,50],
# #     ["lalli",46,58]
# # ]
# # print(student[0])
# # print(student[1][2])

# # student =[
# #     ["varshi",39,40],
# #     ["raji",49,50],
# #     ["lalli",46,58]
# # ]
# # for std in student:
# #     for value in std:
# #         print(value,end=" ")
# #     print()

# # number=[]
# # for i in range(1,6):
# #     number.append(i)
# # print(number)
    
# # for i in number(append(i)):
# #     print(number)

# # number=[]
# # for i in range(1,6):
# #     number.append(i*i)
# # print(number)
    
# # number=[ 1 ,3 ,4,5,6,7]
# # for n in number:
# #     if n%2==0:
# #         print("even",n)
# #     else:
# #         print("odd",n)

# ################## search
# # n=input()
# # target=input("Enter target:")
# # if target in n:
# #     print("found")
# # else:
# #     print("not")

# # number = [2,3,4,5,3,5,6]
# # unique=[]
# # for num in number:
# #     if num not in unique:
# #         unique.append(num)
# # print(unique)

# numbers = [10,30,26,49,100]
# smallest=numbers[0]
# largest=numbers[0]
# for num in numbers:
#     if num < smallest:
#         smallest=smallest+num
#     if num > largest:
#         largest=num
# print("largest:",largest)

# num =[128,126,247,387,496,27,29]
# second_largest = sorted((num))[-2]
# print(second_largest)
# print(min(num))
# a=second_largest+min
# print(a)

############ tpo sir#################
# s= input()
# for i in range(1,len(s)+1):
#     print(s[:i],end=" ")
#     print()

# for n in range(0,26):
#     if n > 1:
#         for i in range(2,n):
#             if n % i ==0:
#                 break
#         else:
#                 print(n)
num =2
for i in range(1,4):
    if i == 1:
        count =1
    elif i == 2:
        count =3
    else: 
        count =5
    for j in range(3-i):
        print("   ",end="")
    printed = 0
    while printed < count:
        prime=True
    for k in range(2,num):
        if num % k == 0:
            prime= False
            break
        if prime:
            print(f"{num:2}",end=" ")
            printed += 1
        num += 1
    print()

        

    # for j in range(1,i+1):
    #     print(j,end=" ")
    # for j in range(i-1,0,-1):
    #     print(j,end=" ")
    # print(" ")
    # print()
