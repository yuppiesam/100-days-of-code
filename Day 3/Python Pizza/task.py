print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")
#pizza_cost = 0
#extra_cheese = 0
#Total_Cost = 0
if size == "S":
    pizza_cost = 15
    Total_Cost = 0
    if pepperoni == "Y" and extra_cheese == "Y":
        pizza_cost += 2
        extra_cheese = 1
        Total_Cost = pizza_cost + extra_cheese
        print(f"Your final bill is: ${Total_Cost}" + '.')
    elif pepperoni == "Y" and extra_cheese == "N":
        pizza_cost += 2
        extra_cheese = 0
        Total_Cost = pizza_cost + extra_cheese
        print(f"Your final bill is: ${Total_Cost}" + '.')

    elif pepperoni == "N" and extra_cheese == "Y":
        pizza_cost += 0
        extra_cheese = 1
        Total_Cost = pizza_cost + extra_cheese
        print(f"Your final bill is: ${Total_Cost}" + '.')
    else:
        print("Your final bill is: $" + str(pizza_cost) + '.')


if size == "M":
    pizza_cost = 20
    Total_Cost = 0
    if pepperoni == "Y" and extra_cheese == "Y":
        pizza_cost += 3
        extra_cheese = 1
        Total_Cost = pizza_cost + extra_cheese
        print(f"Your final bill is: ${Total_Cost}" + '.')
    elif pepperoni == "Y" and extra_cheese == "N":
        pizza_cost += 3
        extra_cheese = 0
        Total_Cost = pizza_cost + extra_cheese
        print(f"Your final bill is: ${Total_Cost}" + '.')

    elif pepperoni == "N" and extra_cheese == "Y":
        pizza_cost += 0
        extra_cheese = 1
        Total_Cost = pizza_cost + extra_cheese
        print(f"Your final bill is: ${Total_Cost}" + '.')
    else:
        print("Your final bill is: $" + str(pizza_cost) + '.')

if size == "L":
    pizza_cost = 25
    Total_Cost = 0
    if pepperoni == "Y" and extra_cheese == "Y":
        pizza_cost += 3
        extra_cheese = 1
        Total_Cost = pizza_cost + extra_cheese
        print(f"Your final bill is: ${Total_Cost}" + '.')
    elif pepperoni == "Y" and extra_cheese == "N":
        pizza_cost += 3
        extra_cheese = 0
        Total_Cost = pizza_cost + extra_cheese
        print(f"Your final bill is: ${Total_Cost}" + '.')

    elif pepperoni == "N" and extra_cheese == "Y":
        pizza_cost += 0
        extra_cheese = 1
        Total_Cost = pizza_cost + extra_cheese
        print(f"Your final bill is: ${Total_Cost}" + '.')
    else:
        print("Your final bill is: $" + str(pizza_cost) + '.')
#else:
    #print("Enter your choice letter in Capital Letter only.")







