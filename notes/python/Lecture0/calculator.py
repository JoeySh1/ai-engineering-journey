# x = input("What is x? ")
# y = input("what is y? ")

# z = int(x) + int(y)

# print(z)

a = float(input("What is a? "))
b = float(input("What is b? "))

# Create a rounded result to two decimal places
z = round(a + b, 2)

print(f"{z:,}")  #or use print(f"{z:.2f}") to achieve the same