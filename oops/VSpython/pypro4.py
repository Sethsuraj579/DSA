
# add shoping cart in this

# make a dictionary by taking product name and their price
shoping_cart = {"product1": 3000,
                "product2": 4000,
                "product3": 5000,
                "product4": 6000,
                "product5": 7000,
                "product6": 8000
                }
print("Welcome to the shoping cart!")
print("Here is the shoping cart:")

def add_item(item,price):
    shoping_cart[item] = price
    return shoping_cart

print("For exit You type quit")

while True:
    item = input("Enter the item: ")
    if item.lower() == "quit":
        break
    else:
        price = int(input("Enter the price of the item: "))
        add_item(item,price)

def total_price():
    if shoping_cart == {}:
        return "No item in the Cart"
    else:
        total = 0
        for item in shoping_cart:
            total += shoping_cart[item]
        
        return total
    
print("The total price in Shoping Cart is:",total_price())