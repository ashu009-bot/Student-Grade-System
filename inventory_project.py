Pharmacy_inventory =[]

while True :

    print("\n welcome  to the pharmacy inventory system")
    print("1 : New medicine")
    print("2 : Inventory")
    print("3 :Exit")
    print("4 : search the medicine")

    choice = input("Enter your choice (1, 2,3 or 4): ")

    if choice == "1" :

        name = input("enter the name::--")
        price = int(input("enter the price::--"))
        quantity = int(input("enter the quantity::--"))

        new_medicine = { "name" : name , "price" : price , "quantity" : quantity }
        Pharmacy_inventory.append(new_medicine)
        print(f"added new medicine {name} in the self")

    elif choice == "2" :
          for medicine in Pharmacy_inventory:
              print(f"Name: {medicine['name']}, Price: {medicine['price']}, Quantity: {medicine['quantity']}")

    elif choice == "3":
         print("Exit the system ")
         break
         
    elif choice == "4":
        search_name = input("Enter the name of the medicine to search: ")
        found = False  # This is a 'flag' to track if we found it
        
        for medicine in Pharmacy_inventory:
            if medicine["name"].lower() == search_name.lower():
                print(f"--- Found: {medicine['name']} | Price: {medicine['price']} | Stock: {medicine['quantity']} ---")
                found = True
                break  # Stop searching once we find it
        
        if not found:
            print("Medicine not found in inventory.")     