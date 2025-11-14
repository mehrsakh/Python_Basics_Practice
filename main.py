# Python Practice Program – Basics and Variables

# Section 1: Welcome
""" print("Hello world")
print("My name is Mehrsa") """

# Section 2: Variables and Data Types
""" x=10 
name = "mehrsa"
age = "19"
pi = 3.14
print("your name is:" , name , "your age is:" , age) """

# Section 3: Basic Calculations
""" a = 5
b = 12
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(b%a)
print(a**b)
print(a//b) """

# Exercise: Calculate area of a rectangle
""" height = 7
width = 3
print("area:" , height * width) """

#User Input and Basic Calculations
""" length = int(input("enter length:"))
width = int(input("enter width:"))
area = length * width
perimeter = 2 * (length + width)
print ("area is:" , area , "\n" , "perimeter is:" , perimeter) """

#Sum, Subtraction, Multiplication, Division
""" num1 = int(input("enter number1:"))
num2 = int(input("enter number 2 :"))
num3 = int(input("enter number 3:"))
sub = num1 - num2 - num3
mul = num1 * num2 * num3
div = num1 / num2 / num3
print("sub is:" , sub , "mul is:" , mul , "div is:" , div) """

#Conditional Statements (if/else)
""" num1 = int(input("enter num1:"))
num2 = int(input("enter number2:"))
if  num1 > num2 :
    print("number 1 is greater")

elif num1 < num2:
    print("number 2 is greater")
else:
    print("both number is equal") """
    
#Print Numbers Using Loops
""" for i in range(1, 11):
    print(i) """

""" i = 1 
while i<=10 :
    print(i)
    i+=1 """

#Sum of Numbers from 1 to n
""" 
n = int(input("Enter a positive number n: "))
total = 0
for i in range(1, n + 1):
    total += i  
print("Sum of numbers from 1 to", n, "is:", total) """

#Sum of Numbers from 1 to n (Using while loop)
""" n = int(input("Enter a positive number n: "))

total = 0
i = 1

while i <= n:
    total += i  
    i += 1      

print("Sum of numbers from 1 to", n, "is:", total) """

#Working with Lists and Loops
""" numbers = [2, 5, 8, 3, 10]
total = 0 
for num in numbers :
    print (num)
    total+= num
    print("Total sum:", total) """

#Print Even Numbers from a List
""" numbers = [2, 5, 8, 3, 10, 7, 6]
for num in numbers:
    if num % 2 == 0:
        print("Even number:", num) """

#Nested Loops
""" for i in range (1, 3):
    for j in range (2, 5):
        print(i,j) """

#Multiplication Table
""" for i in range(1, 6):
    for j in range(1, 6):
        print("i*j=" , i*j) """

#Basic Functions
""" def numbers (a , b):
    result = a + b 
    return result 

sum = numbers (4 , 6)
print("sum is:" ,  sum) """


""" def mul_numbers(a , b):
    mul = a * b 
    return mul

mul = mul_numbers(8 , 7)
print("mul is:" , mul) """

#  Sum of Numbers in a List Using a Function

""" def sum_list(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

numbers = [2, 5, 8, 3, 10]

total_sum = sum_list(numbers)
print("Total sum:", total_sum) """

#Sum of Even Numbers in a List Using a Function
""" def sum_even(numbers):
    total = 0
    for num in numbers:
        if num % 2 == 0:
            total += num  
    return total  

numbers = [2, 5, 8, 3, 10, 7, 6]
total_sum = sum_even(numbers)
print("Sum of even numbers:", total_sum) """


