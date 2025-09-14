#define the menu of resturent 

menu={
    'Pizza': 250,
    'Burger': 150,
    'Pasta': 200,
    'Salad': 100,
    'coffee': 50,
}
# print(menu)

#greet
print("Welcome to our restaurant!")
print("Here is our menu:")
print("pizza: $250\nBurger: $150\nPasta: $200\nSalad: $100\ncoffee: $50")
print("Please select items from the menu and enter the quantity.")

order_total=0

item1=input("Enter the first item you want to order: ")
if item1 in menu:
     order_total+=menu[item1]
     print("you item {item1} is orderes ")

else:
    print("Sorry, we don't have that item  on the menu.")

another_item=input("Do you want to order another item? (yes/no): ")
if another_item == 'yes':
         item2=input("enter second oder idem: ")
         if item2 in menu:
              order_total += menu[item2]
              print("you item {item2} is orderes ")

         else:    
              print("Sorry, we don't have that item  on the menu.")

print(f"Your total order amount is: ${order_total}")
