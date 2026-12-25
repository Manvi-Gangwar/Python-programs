a=int(input("Enter a number to find its factorial: "))
factorial=1
for i in range(1, a+1):
    factorial *= i
print("The factorial of", a, "is", factorial)