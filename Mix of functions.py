r=float(input("Enter radius : "))
def circle_circumference(r):
    return 2*3.14*r
print(circle_circumference)
def weather_condition():
    print("Weather is good in", autumn)
    print("Weather is same in ", spring)
spring = "spring"
autumn = "autumn"
weather_condition()
def add(p, q):
    return p+q
def subtract(p, q):
    return p-q
def multiply(p, q):
    return p*q
def divide(p, q):
    return p / q
print("Please select operation (a. add/b. subtract/c. multiply/d. divide)")
choice = input("Please enter choice (a/b/c/d): ")
num_1 = int(input("Enter first number : "))
num_2 = int(input("Enter second number : "))
if choice == "a":
    print(num_1, "+", num_2, "=", add(num_1, num_2))
elif choice == "b":
    print(num_1, "-", num_2, "=", subtract(num_1, num_2))
elif choice == "c":
    print(num_1, "*", num_2, "=", multiply(num_1, num_2))
elif choice == "d":
    print(num_1, "/", num_2, "=", divide(num_1, num_2))
else:
    print("Syntax Error")