name = input("Enter Student name:")
age = int(input("Enter age"))
m1 = int(input("Enter subject 1 Marks:"))
m2 = int(input("Enter subject 2 Marks:"))
m3 = int(input("Enter subject 3 marks:"))
total = m1+m2+m3
average = total/3
print("student name:",name)
print("age:",age)
print("total marks",total)
print("average:",average)
if average >= 35:
    print("Result:PASS")
else:
    print("Result:FAIL")