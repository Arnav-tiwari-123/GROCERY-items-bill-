items = (("Rice", 500),
    ("Sugar", 200),
    ("Milk", 60),
    ("Bread", 40),
    ("Oil", 150))


while True:
    print("1. Add Item")
    print("2. Subtract Amount")
    print("3. Multiply Bill")
    print("4. divide bill")
    print("5. Show Total Bill")
    print("6. go out")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        item_no = int(input("Enter item number: "))
        total += items[item_no - 1][1]
        print("Item added")

    elif choice == 2:
        amount = float(input("Enter amount to subtract: "))  
        total -= amount
        print("Amount subtracted")

    elif choice == 3:
        factor = int(input("Enter multiplication factor: ")) 
        
        total *= factor
        print("Bill multiplied")
        
    elif choice == 4:
        
        factor = int(input("enter dividing factor"))
        print(" divide successful")

    elif choice == 5:
        print("Current Total Bill =", total)

        

    elif choice == 6:
        print("Thank You!")
        break

    else:
        print("wrong choice")
        
        
        