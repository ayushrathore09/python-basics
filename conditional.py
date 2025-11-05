a = input("enter name: ").lower()
print(a)

if a == "ayush" or a == "AYUSH":
    print("good")
else:
    print("bad")   

num1 = int(input("enter first number: "))
num2 = int(input("enter second number: "))


x = input("enter the operator: (+, -, *, /): ")
if x == "+":
    print("you have selected addition")
    print("the sum is: ", num1 + num2)
elif x == "-":
    print("you have selected subtraction")
    print("the difference is: ", num1 - num2)
elif x == "*":
    print("you have selected multiplication")
    print("the product is: ", num1 * num2)
elif x == "/":
    print("you have selected division")
    print("the quotient is: ", num1 / num2)
else:
    print("you have selected invalid operator")