# num =[10,25,35,40]
# largest =num[0]
# for num in num:
#     if num > largest:
#         largest = num
# print(largest)


# num=[2,5,11,7]
# target= 9
# for i in range(len(num)):
#     for j in range(i+1,len(num)):
#         if num[i]+num[j] == target:
#              print([i,j])

################### TPO SIR#################
# s = "A2B4C6"
# result=[]
# for i in range(0,len(s),2):
#     char = s[i]
#     count = int(s[i+1])
#     part=""
#     for j in range(count):
#         if j % 2==0:
#             part += char.upper()
#         else:
#             part += char.lower()
#     result.append(part)
#     print("".join(result))

# # num =[10,20,60,40,30]
# search=60
# for num in num:
#     if search == num:  
#         print(num)
#         print("Element Found!")

# s = input()
# result=""
# i=0
# while i <len(s):
#     if s[i].isalpha():
#         char = s[i]
#         i +=1
#         num =""
#         while i<len(s) and s[i].isdigit():
#             num +=s[i]
#             i += 1
#         count=int(num)
#         for j in range(count):
#             if j % 2 ==0:
#                 result += char.upper()
#             else:
#                 result += char.lower()
# print("output:",result)

# num =[10,25,16,18,20]
# left=0
# right=len(num)-1
# while left<right:
#     num[left],num[right] =num[right],num[left]
#     left+=1
#     right-=1
#     print(num)

# s=input("Enter a string:")
# left=0
# right=len(s)-1
# while left<right:
#     if s[left]==s[right]:
#         print("palindrome")
#         break
#     left += 1
#     right -=1
# else:
#         print("not palindrome")
# print(s)


# s=input()
# result=s.split()
# reverse=" "
# for ch in s:
#     reverse = ch+reverse
# print(reverse)

# word=input()
# words=word.split()
# for ch in words:
#     print(ch[::-1],end=" ")

# price=[7,4,5,3,2,1]
# max_profit=0
# for i in range(len(price)):
#     for j in range(i+1,len(price)):
#         profit=price[i]-price[j]
#         if profit>max_profit:
#             max_profit=profit
# print("Maximum profit:",max_profit)

# num1=[1,2,3,0,0,0]
# m=3
# num2=[2,5,6]
# n=3
# num1=num1[:m] +num2
# num1.sort()
# print(num1)

# num1=[1,2,3,0,0,0]
# m=3
# num2=[2,5,6]
# n=3
# num1=num1[:m]+num2
# l=0
# r=len(num1)-1
# while l<r:
#     num1[l],num1[r]=num1[r],num1[l]
#     break
# l+=1
# r-=1
# num1.sort()
# print(num1)


# num=[1,1,2,2,3,4,4]
# unique=[]
# for num in num:
#     if num not in unique:
#         unique.append(num)
# print(unique)
# print(len(unique))

# num=[1,1,2,2,3,4,4]
# unique=set(num)
# print(unique)

# num=[1,1,2,2,3,4,4]
# start=1
# end=len(num)-2
# unique=[]
# while start < end:
#     if start != end:
#         unique.append(start)
#     start +=1
# print(unique)


########################################################

# num=[1,1,2,2,3,4,4]
# i=0
# for j in range(1,len(num)):
#     if num[i] != num[j]:
#         i +=1
#         num[i]=num[j]
# k=i+1
# print("Unique element:",num[:k])
# print("number of unique element",k)

