from Database import connect

class Inventory:
    def add_product(self,name,price,quantity):
        db = connect()
        cursor = db.cursor()
        cursor.execute("INSERT INTO products(name,price,quantity) VALUES(?,?,?)",(name,price,quantity))
        db.commit()
        db.close()
        print("Product added")




    def show_products(self):
        db = connect()
        cursor = db.cursor()
        cursor.execute( "SELECT * FROM products")
        products = cursor.fetchall()
        for product in products:
            print(product)
        db.close()




    def update_stock(self,product_id,amount):
        db = connect()
        cursor = db.cursor()
        cursor.execute("UPDATE products SET quantity=quantity+? WHERE id=?",(amount,product_id))

        db.commit()
        db.close()

        print("Stock updated")




    def sell_product(self,product_id,quantity):
        db = connect()
        cursor = db.cursor()
        cursor.execute("SELECT price,quantity FROM products WHERE id=?",(product_id,))
        product = cursor.fetchone()

        if product is None:
            print("Product not found")
            return

        price = product[0]
        stock = product[1]

        if stock >= quantity:
            total = price * quantity
            cursor.execute("UPDATE products SET quantity=quantity-? WHERE id=?",(quantity,product_id))
            cursor.execute("INSERT INTO sales(product_id,quantity,total) VALUES(?,?,?)",(product_id,quantity,total)
)
            db.commit()
            print("Sale completed")
        else:
            print("Not enough stock")

        db.close()


    def delete_product(self,product_id):
        db = connect()
        cursor = db.cursor()
        cursor.execute("DELETE FROM products WHERE id=?",(product_id,) )

        db.commit()
        db.close()

        print("Product removed")