# Practice problem of a product store to summerize the above concepts !(includes three parts in the same que)

class product:
    count = 0

    def __init__(self,name,price):  #constructor
        self.name = name
        self.price = price
        product.count += 1  # to access the class attribute we use the class name

    def get_info(self):  # instance method
        print(f"Price of {self.name} is Rs. {self.price}")

    @classmethod
    def get_count(cls):
        print(f"Total products in store = {cls.count}")

    @staticmethod
    def calc_discount(price, discount):
        print(f"Discounted price = {price - (price * discount/100)}")

p1 = product("Phone", 10_000)
p2 = product("Laptop", 50_000)
p3 = product("Pen", 10)

# p1.get_info()
# p2.get_info()
# p3.get_info()

product.get_count()

product.calc_discount(30_000,10)
p1.calc_discount(p1.price,15)