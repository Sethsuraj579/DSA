# Product data: (Product ID, Price, Stock Quantity)
products = [
    ("p001", 150.00, 5),
    ("p002", 200.00, 0),
    ("p003", 50.50, 10),
   # ("p004", "99.99", 3), # Here the Price is in string so here it show the item is out of stock so we make price in string
    ("p004", 99.99, 3),
    ("p005", 300.00, 0),
   # ("p006", 75.00, -1), # Here the stock Quantity in Negative so this show the same as out of stock so here we make this greater than 0
    ("p006", 75.00, 1),
]

def process_stock(product_list):
    total_value = 0
    out_of_stoock_items = []

    for product in product_list:
        # Calculate the value of each product in stock

        # here we cant multiply the tuple
       # stock_value = product[1] * product[2] 
       
       #Instead of this we can use this code
        stock_value = product[1] * product[2] if isinstance(product[1], (int, float)) and isinstance(product[2], int) and product[2] >= 0 else 0
        # wrong
        #total_value = stock_value

        #right
        total_value += stock_value

        #Check for out of stock items
        if stock_value == 0:
            # here in list have no attribute 'add'
            #out_of_stoock_items.add(product[0]) 
             
            #right
            out_of_stoock_items.append(product[0])

    return total_value, out_of_stoock_items
stock_value, low_stock = process_stock(products)

print(f"Total value of all stock: {stock_value}")
print(f"Out of stock products: {low_stock}")