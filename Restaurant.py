pizzas = {"Margherita": 100, "Pepperoni": 120,  "Meat Lovers": 150, "Chicken": 130}  
burgers = {"Beef": 100, "Chicken": 80, "Bacon": 120}  
drinks = {"Coke": 30, "Sprite": 25, "Fanta": 25, "Pepsi": 30}  
soups = {"Chicken Soup": 50, "Beef Soup": 60,  "Mushroom Soup": 40}  
desserts = {"Ice Cream": 50, "Chocolate Cake": 60,  "Cheese Cake": 70} 

menu={
    "Pizzas": pizzas,
    "Burgers": burgers,
    "Drinks": drinks,
    "Soups": soups,
    "Desserts": desserts
}


message="""
Welcome to the Restaurant!
Please select an item from the menu above.
1.Pizzas
2.Burgers
3.Drinks
4.Soups
5.Desserts
Type 'q' to quit and see your order."""
order = []

while True:
    print(message)
    choice = input("Enter your choice (or 'q' to quit): ").strip().lower()
    if choice == 'q':
        break
    elif  choice=="1" or choice=="pizzas" or choice=="pizza":
        category = "Pizzas"
        for item, price in menu[category].items():
            print(f"{item}: ${price}")
            
        order_item = input("Enter the name of the pizza you want to order: ").strip()
        if order_item in menu[category]:
            
            order.append((order_item, menu[category][order_item]))
            print(f"{order_item} added to your order.")


    elif choice=="2" or choice=="burgers" or choice=="burger":
        category = "Burgers"
        for item, price in menu[category].items():
            print(f"{item}: ${price}")


    elif    choice=="3" or choice=="drinks" or choice=="drink":
        category = "Drinks"
        for item, price in menu[category].items():
            print(f"{item}: ${price}")


    elif  choice=="4" or choice=="soups" or choice=="soup":
        category = "Soups"
        for item, price in menu[category].items():
            print(f"{item}: ${price}")



    elif    choice=="5" or choice=="desserts" or choice=="dessert":
        category = "Desserts"
        for item, price in menu[category].items():
            print(f"{item}: ${price}")


    else:
        print("Invalid choice. Please try again.")
        continue
    