#Mini Store Program#

menu = {
"pizza": 120.50,
"popcorn": 200.75,
"fries": 100.00,
"chips": 70.00,
"soda": 60.25,
"Lemonade": 95.00,
}
cart = []

total = 0

print(" ------MENU------ ")
for key, value in menu.items():#dictionary.items() >> returns key and value together
    print(f"item {key:10} {value} L.E")
print("-------------------")

while True :
    food = input("select an item from the menu (q to quit): ").lower()

    if food == "q":
        break
    elif menu.get(food) is not None :
        cart.append(food)

print("------your food------")
for food in cart:
    total += menu.get(food)
    print(food, end=" ")

print()
print(f"total is {total :.2f} L.E")