age = int(input("Enter the age : "))
if age % 2 == 0:
    print("Even")
else:
    print("Odd")

#if_elif_else

mark = 65
if mark >= 80:
    print("A+")
elif(mark >= 70):
    print("A")
elif(mark >= 60):
    print("B")
else:
    print("Fail")

num = int(input("Enter the number : "))
if(num > 0):
    print("Positive Number")
elif(num < 0):
    print("Negative Number")
else:
    print("Zero")