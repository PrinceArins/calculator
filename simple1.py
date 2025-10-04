num1 = float(input ("Enter the first number: "))
num2 = float(input("Enter the second number: "))
operator = input("enter operation (+-*/): "are)
if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    result = num1 / num2
else:
    result = "math error"
print(result)                   