# file = open("student.txt","w")
# file.write("name:varshi\n")
# file.write("Age:21\n")
# file.write("course:python\n")
# file.close()
# print("Data is saved successfully")

######################## read ######################
# file = open("student.txt","r")
# data = file.read()
# print(data)
# file.close()
# file = open("student.txt","r")
# data = file.readlines()
# print(data)
# file.close()

######################### append ################
# file = open("student.txt","a")
# file.write("city:nrt\n")
# file.close()
# print("data is saved successfully")

###################### student detalis #########################
# file = open("student txt","w")
# file.write("name:varshitha\n")
# file.write("age:21\n")
# file.write("rollno:24NE1A05U9\n")
# file.write("village:challagundla\n")
# file.close()
# print("data is saved successfully")
# file = open("student txt","a")
# file.write("grade:8.9\n")
# file.write("college:TEC\n")
# file.write("year:3rd\n")
# file.close()
# print("new added is add")
# file = open("student txt","r")
# data = file.read()
# print(data)
# file.close()

# ####################### CSV FILE ####################
# # import csv
# # student=[ ["name","age","marks"],
# # ["varshi",21,89],
# # ["ramesh",29,79],
# # ["sai",22,76]
# # ]
# # with open("student.csv","w",newline="") as file:
# #     write = csv.writer(file)
#     write.writerows(student)
# print("csv file created")

# ####################### reader() ####################
# import csv
# with open("student.csv","r") as file:
#     reader=csv.reader(file)
#     for row in reader:
#         print(row)


################## try except finnaly ########################

# try:
#     a=int(input("enter first number:"))
#     b=int(input("enter second number:"))
#     result = a/b
#     print("result:",result)
# except ZeroDivisionError:
#     print("cannot divide by zero")
# except ValueError:
#     print("please entr number only")
# finally:
#     print("program executed successfully")

################# custom message######################
# age=int(input("enter your age:"))
# if age <= 18:
#     raise ValueError(" age must be 18 above")
# else:
#     print("you are eligible")

# try:
#     age=int(input("Enter  your age:"))
#     if age >= 18 :
#         raise ValueError("age must be 18 above")
#     else:
#         print("you r not eligible")
# except ValueError:
#     print("error")
# finally:
#     print("program executed")


################## JSON ###############################
# import json
# student={
#     "name":"varshi",
#     "course":"python",
#     "age":21
# }
# data = json.dumps(student)
# print(data)

# import json
# student='{"name":"varshi","course":"python","age":21}'
# data =json.loads(student)
# print(data["age"])


# https://codeshare.io/aJmbqz

# import math
# print(math.sqrt(25))
# print(math.factorial(5))
# print(math.ceil(4.2))
# print(math.floor(4.8))
# print(math.pi)


# import random
# number=random.randint(1,100)
# print("random number:",number)

# import random
# number1=random.randint(1,100)
# number2=random.randint(2,200)
# print("random number:",number1,number2)
# print("random number:",number2)


# import random
# a,b=random.randint(1,100) ,random.randint(1,100)
# print("random number",a,b)

# import random
# name =["varshi","ramesh","sai","lalli","kittu"]
# a=random.sample(name,2)
# print("random name:",a)

# import random
# sercet=random.randint(1,10)
# guess= int(input("guess the number:"))
# if guess ==sercet:
#     print("correct(●'◡'●)😍! the number was:",sercet)
# else:
#     print("hoo noo!!!!😂😂😂",sercet)

# import random
# opinion=["rock","paper","scissors"]
# computer=random.choice(opinion)
# user= input("choose rock,paper or scissors:").lower()
# print("computer choose:",computer)
# print("you choose:",user)
# if user == computer :
#     print("its a tie😊!!")
# elif user == "rock" and computer == "scissors":
#     print("you win!!!")
# elif user == "paper" and computer == "rock":
#     print("computer won")
# elif user == "scissors" and computer ==" paper":
#     print("you won!!!!")
# elif user in opinion:
#     print("computer win!!!")
# else:
#     print("invalid")


# import datetime
# date="2026-12-23"
# reverse_date="-".join(date.split("-")[::-1])
# print(reverse_date)
# today = datetime.date.today()
# now=datetime.datetime.now()
# print("current date and time:",now)
# print("Today's Date",today)

# import datetime
# date=input()
# reverse_date="-".join(date.split("-")[::-1])
# print(reverse_date)
# today=datetime.datetime.today()
# now=datetime.datetime.now()
# print("current date and time:",now)
# print("Today's Date",today)


# import datetime
# date=input()
# reverse_date="-".join(date.split("-")[::-1])
# print(reverse_date)
# today=datetime.datetime.today()
# now=datetime.datetime.now()
# print("current date and time:",now)
# print("Today's Date",today)
# import datetime
# date=input()
# reverse_date="-".join(date.split("-")[::-1])
# print(reverse_date)
# today=datetime.datetime.today()
# now=datetime.datetime.now()
# print("current date and time:",now)
# print("Today's Date",today)

# import datetime
# now=datetime.datetime.now()
# print("current date and time:",now)
# print(

# try:
#     a=int(input("enter first number:"))
#     b=int(input("enter second number:"))
# #addition
#     result=[]
#     print("addition:",a+b)
#     print("subration:",a-b)
#     print("multipication:",a*b)
#     print("division:",a/b)
#     print("modulus:",a%b)
# except ZeroDivisionError:
#     print("cannot divide with zero")
# except ValueError:
#     print("please enter a number only")
# except TypeError:
#     print("datatype is not suitable")
# finally:
#     print("successfully executed")


# import math 
# print(math.sqrt(25))
# print(math.factorial(6))
# print(math.ceil(4.2))
# print(math.floor(4.8))
# print(math.pi)
import json
student = {
    "name":"varshi",
    "age":
}
data=json.dumps(students)
print(data)