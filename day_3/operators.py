age = 15 # integer
height = 5.5 # float
complexnum = 1 +3j #complex

# Area of triangle
print("=== Area of triangle ===")
base = input('base: ')
height = input('height: ')
area = int(base) * int(height) * 1/2
print("Area: ",area)

# 8. Calculate slope, x-int, y-int of y = 2x - 2
print("Slope: ",2)
print("Y-int: ",2*0-2)
print("X-int: ",1)

# 9 (2,2) (6,10)
print("Slope: ", (10-2)/(6-2))
print("Pythagorean Theorem: ", ((6-2)**2 + (10-2)**2)**(1/2))

# 18 check if floor division of 7/3 = int(2.7)
print("7 // 3 == int(2.7): ", 7 // 3 == int(2.7))

# 19-20
print("""type("10") == type(10): """, type("10") is type(10))
print("int(9.8) == 10: ", int(9.8) == 10)

# 21
print("=== Calculate Payday ===")
hours = int(input("Hours worked: "))
pay = int(input("Pay per hour: "))
print("Pay: ", hours * pay)

# 23
a = 1
print(a, " ", a**0, " ", a**1 , " ", a**2 , " " , a**3)
a += 1
print(a, " ", a**0, " ", a**1 , " ", a**2 , " " , a**3)
a += 1
print(a, " ", a**0, " ", a**1 , " " , a**2 , " " , a**3)
a += 1
print(a, " ", a**0, " ", a**1 , " " , a**2 , " " , a**3)
a += 1
print(a, " ", a**0, " ", a**1 , " " , a**2 , " " , a**3)