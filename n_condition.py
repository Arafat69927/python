result = input("Choose : Pass(p) / Fail(f)")
if result == 'p':
    mark = int(input("Enter your mark: "))
    print("You are Passed")
    if mark >= 80:
        print("A+")
    elif(mark >= 70):
        print("A")
    else:
        print("B")
else:
    print("You're failed")
