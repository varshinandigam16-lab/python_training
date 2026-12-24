############### Tpo sir ##############
# for i in range(1,6):
#     for j in range(5-i):
#         print(" ",end=" ")
#     for j in range(1,i+1):
#         print(j,end=" ")
#     for j in range(i-1,0,-1):
#         print(j,end=" ")
#     print(" ")
# print()


############## While loop #############
# i=1
# while i <= 5:
#     print("hii")
#     i=i+1
# i=1
# while i  >= 10:
#     print(i)

# i=1
# while i <= 10:
#     print(i)
#     i +=2
#     print("odd")

# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j,end=" ")
#     for j in range(i-1,0,-1):
#         print(j,end=" ")
#     print(" ")
# print()

# for i in range(1,6):
#     for j in range(5-i):
#         print(" ",end=" ")
#     for j in range(1,i+1):
#         print(chr(65+j),end=" ")
#     for j in range(i-1,0,-1):
#         print(chr(65+j),end=" ")
#     print(" ")
# print()

# for i in range (1,16):
#     if i == 5:
#         break
#     print(i)

################### contiue #############
# for i in range(3,101):
#     if i%3==0 // i%5==0:
#         continue
#     print(i)

#################3 pass ########################
# for i in range(1,6) :
#     if i == 3:
#         pass
#     print(i)

################# strings #######################
# name= "varshi"
# college ='tec'
# city="'nrt'"
# # print(name)
# # print(college)
# # print(city)
# print(name[1])
# print(name[2])
# print(name[3])
# print(name[-1])
# print(college[-3])

#################### slice ########################

# name="varshi"
# college="tec college"
# city="nrt"
# print(name[1:3])
# print(college[-7:])
# print(city[-1:])

# message = "i love python"
# new_message = message.replace("love","hate")
# print(new_message)

# message = "i love python"
# result=message.split()
# print(result)
# word =["i","love","python"]
# result=" ".join(word)
# print(result)

##################### string format ######################
# name = "varshi"
# age=21
# print(f"my name is {name}")
# print(f"i am {age} years old")

# name = "Varshitha"
# count = 0
# for ch in name:
#     if ch in "aeiou":
#         count=count+1
# print("Total Vowels:",count)

# name = "Varshitha"
# count = 0
# for ch in name:
#     if ch not in "aeiou":
#         count=count+1
# print("Total Vowels:",count)
  ###################### reverse#####################

# word = "ramalalitha"
# reverse = ""
# for ch in word:
#     reverse=ch+reverse
# print(reverse)

###################### star ######################
# for i in range(1,7):
#     for j in range(7-1):
#         print(" ",end="")
#     for j in range(i+1):
#         print("*",j)
#     for j in range(i-1,0,-1):
#         print("*",j) 


################ pailndrome ##################3
# word= input("enter a name:")
# reverse = word[::-1]
# if word == reverse:
#     print("palindrome")
# else:
#     print("Not palindrome")

################## duplicate #######################
# name="varshitiha"
# count =0
# for ch in name:
#     if ch in "name":
#         count = count+1
# print("total number of dulipcate:",count)

# word="swiss"
# for ch in word:
#     print(ch,"appears",word.count(ch),"times")

# word = "varshitha"
# for ch in word:
#     if word.count(ch)==1:
#         print("non repeating:",ch)

# a=int(input())
# reverse = a[::-1]
# if a == reverse:
#     print("palindrome")
# else:
#     print("Not palindrome")


################ number contiue ###################
# num=1
# for i in range(1,6):
#     for j in range(i):
#         print(num,end=" ")
#         num += 1
#     print()

word= input("enter a string:")
reverse=" "
for ch in word:
    reverse =ch+reverse
    result=reverse
print(result)
