# # Ask the user for their name, remove whitespace from the str and capitalize the first letter of each word
# name = input("What's your name? ").strip().title()

# # Print the output
# print(f"hello, {name}"

def main():

    # Output using our own function
    name = input("What's your name? ")
    hello(name)

    # Output without passing the expected arguments
    hello()


# Create our own function
def hello(to="world"):
    print("hello,", to)


main()


# def main():
#     x = int(input("What's x? "))
#     print("x squared is", square(x))


# def square(n):
#     return n * n


# main()