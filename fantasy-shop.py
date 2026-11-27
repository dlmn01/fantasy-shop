print("Welcome to the Fantasy Item Shop!")
name = input("What is your name? ")
gold = 100
inventory = []

print("Hello " + name + "! You have " + str(gold) + " gold.")

items = ["Sword", "Shield", "Potion", "Bow"]
prices = [50, 40, 20, 60]

while True:
    print()
    print("=== Fantasy Item Shop ===")
    print()

    for i in range(4):
        print(str(i + 1) + ". Buy " + items[i] + " (" + str(prices[i]) + " gold)")

    print("5. View Inventory")
    print("6. Exit Shop")

    choice = input("What would you like to do? ")

    match choice:
        case "1":
            if gold >= prices[0]:
                gold = gold - prices[0]
                inventory.append(items[0])
                print("You bought a " + items[0] + "!")
                print("Remaining gold: " + str(gold))
            else:
                print("You don't have enough gold!")
        case "2":
            if gold >= prices[1]:
                gold = gold - prices[1]
                inventory.append(items[1])
                print("You bought a " + items[1] + "!")
                print("Remaining gold: " + str(gold))
            else:
                print("You don't have enough gold!")
        case "3":
            if gold >= prices[2]:
                gold = gold - prices[2]
                inventory.append(items[2])
                print("You bought a " + items[2] + "!")
                print("Remaining gold: " + str(gold))
            else:
                print("You don't have enough gold!")
        case "4":
            if gold >= prices[3]:
                gold = gold - prices[3]
                inventory.append(items[3])
                print("You bought a " + items[3] + "!")
                print("Remaining gold: " + str(gold))
            else:
                print("You don't have enough gold!")
        case "5":
            if inventory == []:
                print("Your inventory is empty!")
            else:
                for item in inventory:
                    print("- " + item)
        case "6":
            print("Thanks for visiting, " + name + "!")
            print("You have " + str(gold) + " gold left.")
            break
        case _:
            print("Wrong choice!")
