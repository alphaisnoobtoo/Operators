1
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)

2
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
if a == b:
    print("The numbers are equal.")
else:
    print("The numbers are not equal.")

3
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
if a > b:
    print("The first number is greater than the second number.")
else:
    print("The first number is not greater than the second number.")

4
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
if a <= b:
    print("The first number is <= to the second number.")
else:
    print("The first number is > the second number.")

5
marks = int(input("Enter the students marks: "))
if marks >= 40:
    print("The marks are >= to 40.")
else:
    print("The marks are < 40.")

6
age = int(input("Enter the age: "))
if age >= 18:
    print("older>18.")
else:       
    print("not older>18.")

7
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print(f"{a} == {b}: {a == b}")
print(f"{a} != {b}: {a != b}")
print(f"{a} > {b}: {a > b}")
print(f"{a} < {b}: {a < b}")
print(f"{a} >= {b}: {a >= b}")
print(f"{a} <= {b}: {a <= b}")

8
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print(a > 10 and b > 10)

9
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print(a > 50 or b > 50)

10
x = int(input("Enter a number: "))
print(not(x > 10))

11
age = int(input("Enter age: "))
print(age >= 18 and age <= 60)

12
n = int(input("Enter a number: "))
print(n % 2 == 0)

13
n = int(input("Enter a number: "))
print("Square:", n ** 2)
print("Cube:", n ** 3)

14
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
total = a + b + c
avg = total / 3
print("Total:", total)
print("Average:", avg)

15
price = float(input("Enter price: "))
quantity = int(input("Enter quantity: "))
total = price * quantity
print("Total Bill:", total)

16
n = int(input("Enter a number: "))
print(n % 2)
print(n % 3)
print(n % 5)
print(n % 10)

17
a = [10, 20, 30, 40, 50]
print("First:", a[0])
print("Middle:", a[2])
print("Last:", a[4])

18
a = (10, 20, 30, 40, 50)
print(a[0] == a[4])
print(a[0] > a[4])
print(a[0] < a[4])

19
s = {10, 20, 30, 40, 50}
n = int(input("Enter a number: "))
print(n in s and n > 0)

20
student = {
    "name": "Rahul",
    "age": 20,
    "marks": 75
}
print(student["marks"] >= 50)

21
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print(a > b and a > 0 and b > 0)

22
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print(a == 100 or b == 100)

23
n = int(input("Enter a number: "))
print(n % 3 == 0 and n % 5 == 0)

24
n = int(input("Enter a number: "))
print(n % 3 == 0 or n % 5 == 0)

25
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
add = a + b
sub = a - b
mul = a * b
div = a / b
mod = a % b
print("Addition:", add)
print("Subtraction:", sub)
print("Multiplication:", mul)
print("Division:", div)
print("Modulus:", mod)
print("Addition > Subtraction:", add > sub)
print("Multiplication > Addition:", mul > add)
print("Division == Modulus:", div == mod)

26
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
l = [a, b]
print("Sum:", l[0] + l[1])
print("Product:", l[0] * l[1])
print("Comparison:", l[0] > l[1])

27
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
t = (a, b, c)
print(t[0] > 10 and t[1] > 10 and t[2] > 10)

28
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
s = {a, b, c}
print(100 < max(s))

29
student = {
    "maths": 80,
    "science": 70,
    "english": 90
}
total = student["maths"] + student["science"] + student["english"]
percentage = total / 3
print("Total:", total)
print("Percentage:", percentage)
print("Passed:", percentage >= 50)

30
price = float(input("Enter price: "))
quantity = int(input("Enter quantity: "))
discount = float(input("Enter discount percentage: "))
total = price * quantity
final = total - (total * discount / 100)
print("Final Price:", final)

31
salary = float(input("Enter salary: "))
bonus = float(input("Enter bonus: "))
tax = float(input("Enter tax: "))
final = salary + bonus - tax
print("Final Salary:", final)

32
l = float(input("Enter length: "))
w = float(input("Enter width: "))
area = l * w
perimeter = 2 * (l + w)
print("Area:", area)
print("Perimeter:", perimeter)

33
r = float(input("Enter radius: "))
area = 3.14 * r * r
circumference = 2 * 3.14 * r
print("Area:", area)
print("Circumference:", circumference)

34
n = int(input("Enter a three-digit number: "))
hundreds = n // 100
tens = (n // 10) % 10
units = n % 10
print("Hundreds:", hundreds)
print("Tens:", tens)
print("Units:", units)

35
s = int(input("Enter total seconds: "))
hours = s // 3600
minutes = (s % 3600) // 60
seconds = s % 60
print("Hours:", hours)
print("Minutes:", minutes)
print("Seconds:", seconds)

36
n = int(input("Enter a number: "))
a = n % 2
b = n % 3
c = n % 4
d = n % 5
e = n % 10
print(a, b, c, d, e)
print("Remainders equal:", a == b)
print("First remainder greater:", a > b)

37
x = int(input("Enter x: "))
y = int(input("Enter y: "))
z = int(input("Enter z: "))
print(x > y and x > z)

38
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
result = (a > 50 and b > 50) or (a > 50 and c > 50) or (b > 50 and c > 50)
print(result)

39
a = int(input("Enter marks 1: "))
b = int(input("Enter marks 2: "))
c = int(input("Enter marks 3: "))
d = int(input("Enter marks 4: "))
e = int(input("Enter marks 5: "))
total = a + b + c + d + e
percentage = total / 5
print("Total:", total)
print("Percentage:", percentage)
print(percentage >= 50 and percentage <= 100)

40
a = [10, 20, 30, 40, 50]
first = a[0] + a[1]
last = a[3] + a[4]
print("First sum:", first)
print("Last sum:", last)
print(first > last)

41
person = {
    "age": 25,
    "salary": 30000,
    "experience": 3
}
print(person["age"] >= 18 and person["salary"] >= 20000 and person["experience"] >= 2)

42
basic = float(input("Enter basic salary: "))
hra = float(input("Enter HRA: "))
da = float(input("Enter DA: "))
tax = float(input("Enter tax percentage: "))
gross = basic + hra + da
tax_amount = gross * tax / 100
net = gross - tax_amount
print("Gross Salary:", gross)
print("Tax Amount:", tax_amount)
print("Net Salary:", net)

43
price = float(input("Enter price: "))
quantity = int(input("Enter quantity: "))
discount = float(input("Enter discount percentage: "))
tax = float(input("Enter tax percentage: "))
total = price * quantity
total = total - (total * discount / 100)
final = total + (total * tax / 100)
print("Final Amount:", final)

44
product = {
    "price": 2000,
    "quantity": 6,
    "discount": 10
}
total = product["price"] * product["quantity"]
final = total - (total * product["discount"] / 100)
print("Final Bill:", final)
print("Bill greater than 10000:", final > 10000)

45
t = (10, 20, 30, 40, 50)
total = sum(t)
average = total / 5
print("Total:", total)
print("Average:", average)
print("Average >= 50:", average >= 50)

46
a = {10, 20, 30, 40}
b = {50, 60, 70}
print("Length of A:", len(a))
print("Length of B:", len(b))
print(len(a) > len(b))

47
x = int(input("Enter x: "))
y = int(input("Enter y: "))
z = int(input("Enter z: "))
print("Addition:", x + y + z)
print("Subtraction:", x - y - z)
print("Multiplication:", x * y * z)
print("Division:", x / y)
print("Modulus:", x % y)
print(x > y)
print(y < z)
print(x == z)
print(x > 0 and y > 0)
print(x > 10 or z > 10)

48
student = {
    "name": "Rahul",
    "age": 20,
    "maths": 80,
    "science": 70,
    "english": 90,
    "computer": 85,
    "physics": 75,
    "attendance": 80,
    "assignment_marks": 45
}
total = student["maths"] + student["science"] + student["english"] + student["computer"] + student["physics"]
percentage = total / 5
print("Name:", student["name"])
print("Total:", total)
print("Percentage:", percentage)

49
student = {
    "percentage": 70,
    "attendance": 80,
    "assignment_marks": 45
}
print(student["percentage"] >= 50)
print(student["attendance"] >= 75)
print(student["assignment_marks"] >= 40)
print(student["percentage"] >= 50 and student["attendance"] >= 75 and student["assignment_marks"] >= 40)

50
price = float(input("Enter price: "))
quantity = int(input("Enter quantity: "))
discount = float(input("Enter discount percentage: "))
tax = float(input("Enter tax percentage: "))
delivery = float(input("Enter delivery charge: "))
total = price * quantity
total = total - (total * discount / 100)
total = total + (total * tax / 100)
final = total + delivery
print("Final Bill:", final)
print("Greater than 1000:", final > 1000)
print("Less than 10000:", final < 10000)
print("Between 1000 and 10000:", final >= 1000 and final <= 10000)
print("Equal to 5000:", final == 5000)