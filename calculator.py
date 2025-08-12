value1=int(input("enter the first number "))

value2=int(input("enter the second number "))

operation=input("choose opertion (+, *,/ ,-) ")
if operation == "+":
    result=value1 + value2
elif operation =="*":
    result=value1 * value2
elif operation =="/":
    if value2 == 0:
        result = "Error: Cannot divide by zero"
    else :
        result=value1/value2
elif operation == "-":
    result=value1 - value2
else:
    result="Invalid Operation" 

print(f'{value1} {operation} {value2} = {result}' )

