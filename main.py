from Database import create_tables
from Inventory import Inventory



create_tables()

inventory = Inventory()

while True:
    print("""
1. Add Product
2. View Products
3. Update Stock
4. Sell Product
5. Delete Product
6. Exit

""")
    choice=input("Choose: ")
    if choice=="1":
        name=input("Product name: ")
        price=float(input("Price: "))
        quantity=int(input("Quantity: "))
        inventory.add_product( name,price,quantity )
    elif choice=="2":
        inventory.show_products()
    elif choice=="3":
        id=int(input("Product ID: "))
        amount=int(input("Add stock: "))
        inventory.update_stock(id,amount)
    elif choice=="4":
        id=int(input("Product ID: "))
        quantity=int(input("Quantity sold: "))
        inventory.sell_product( id,quantity)

    elif choice=="5":
        id=int(input("Product ID: "))
        inventory.delete_product(id)
    elif choice=="6":
        break
