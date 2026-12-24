#########################################
# num=[2,3,4,5,6,7,8,9]
# k=5
# for i in range(len(num) -k+1):
#     total = 0
#     for j in range(i,i+k):
#         total += num[j]
#     print(total)

# num=[2,3,4,5,6,7,8,9]
# k=5
# window_sum = sum(num[:k])
# print(window_sum)
# for i in range(k,len(num)):
#     window_sum=window_sum-num[i-k]+num[i]
#     print(window_sum)


# class Hashmap:
#     def __init__(self):
#         self.size = 10
#         self.table=[[] for _ in range(self.size)]
#     def hash_function(self,key):
#         return hash(key) % self.size
#     def insert(self,key,value):
#         index = self.hash_function(key)
#         for pair in self.table[index]:
#             if pair[0] ==key:
#                 pair[1] = value
#                 return
#         self.table[index].append([key,value])
#     def search(self,key):
#         index = self.hash_function(key)
#         for pair in self>table[index]:
#             if pair[0] == key:
#                 return pair[1]
#             return "key is not found"
#     def delete(self,key):
#         index = self.hash_function(key)
#         for pair in self.table[index]:
#             if pair[0] ==key:
#                 self.table[index].remove(pair)
#                 print("key deleted")
#                 return
#             print("key not found")
#     def display(self):
#         for bucket in self.table:
#             for pair in bucket:
#                 print(pair[0],";",pair[1])
# h =Hashmap()
# h.insert("name","rahul")
# h.insert("age",23)
# h.insert("city","nrt")
# print("hash map:")
# h.display()
# print("search:",h.serach("name"))
# h.insert("age",27)
# print("update age:",h.search("age"))
# h.delete("city")
# print("after deletion:")
# h.display()    

# for i in range(1,10):
#     if i % 2 == 0:
#         print(i)
# number=[10,20,30,40,50]
# largest=0
# for num in number:
#     if num > largest:
#         lagrest = num
# print(largest)
# s="madam"
# if s == s[::-1]:
#     print("palindrome")
# else:
#     print("not")

# num=[10,20,30,40,50,60]
# second_largest=lambda num:sorted(set(num))[-2]
# print(second_largest(num))

# n=int(input("enter a number:"))
# a=0
# b=1
# count=0
# while count < n:
#     print(a,end=" ")
#     c=a+b
#     a=b
#     b=c
#     count +=1

# n=int(input("Enter a num:"))
# a=0
# b=1
# for i in range(n):
#     print(a,end=" ")
#     a,b=b,a+b
# def print_number(n):
#     if n==6:
#         return
#     print(n)
#     print_number(n+1)
# print_number(1)

# def prime_number(n):
#     for num in range(2,23):
#         count=0
#     for j in range(1,num+1):
#         if i%n ==0:
#             count +=1
#         if count==2:
#             return
#             print(num)
# print("prime")

# number=[0,1,0,3,12,0]
# position=0
# for i in range(len(number)):
#     if number[i] != 0:
#         number[position] = number[i]
#         position += 1
# while position < len(number):
#     number[position]=0
#     position += 1
# print(number)

# n=[2,2,2,1,1,1,1,1,2]
# freq={}
# for num in n:
#     if num in freq:
#         freq[num] +=1
#     else:
#         freq[num]=1
# for num in freq:
#     if freq[num]>len(n) // 2:
#         print("Majority element:",num)
#         break

# num1=[1,2,2,1]
# num2=[2,2]
# for num1 in num2:
#     if num1 ==num2:
#         continue
# print(num1)

# a=[1,2,2,1]
# b=[2,2]
# list=[]
# for i in range(len(a)):
#     for j in range(len(b)):
#         if a[i] == b[j]:
#             list.append(a[i])
#             print(list)

# s="ababacdba"
# seen = set()
# left=0
# maximum=0
# for right in range(len(s)):
#     while s[right] in seen:
#         seen.remove(s[left])
#         left += 1
#     seen.add(s[right])
#     current_length=right-left+1
#     maximum = max(maximum, current_length)
# print("longest substring length:",maximum)

