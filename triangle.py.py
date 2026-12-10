# Q.2 Triangle  also check  right angled triangle

a= int(input("enter 1st side: "))
b = int(input("enter 2nd side: "))
c = int(input("enter 3rd side: "))

if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print("Equilateral  Triangle")

    elif a == b or b == c or c == a:
        print("Isoscales triangle")

    else:
        print("Scalen Triangle")

    if( (a**2 + b**2 == c**2) or (b**2 + c**2 == a**2) or (a**2 + c**2 == b**2)):
       print("Right angled triangle")

    else:
        print("NOt a right angle triangle")

else:
    print("Invalid triangle")
