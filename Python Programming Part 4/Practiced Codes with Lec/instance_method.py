# Instance method (has self parameter)
# class laptop:
#     storage_type= "ssd"

#     def __init__(self, RAM, storage):
#         self.RAM = RAM
#         self.storage = storage

#     def get_info(self):
#         print(f'Laptop  has {self.RAM} RAM and {self.storage} {self.storage_type}')

# l1= laptop("16 gb","512 gb")
# l2= laptop("8 gb","256 gb")

# l1.get_info()

# class mathod ( uses cls and the @classmethod decorator)

# class laptop:
#     storage_type= "ssd"

#     def __init__(self, RAM, storage):
#         self.RAM = RAM
#         self.storage = storage

#     @classmethod
#     def get_storage_type(cls):
#         print(f'Storage type is = {cls.storage_type}')
    
#     def get_info(self):
#         print(f'Laptop  has {self.RAM} RAM and {self.storage} {self.storage_type}')

# l1= laptop("16 gb","512 gb")

# print(laptop.get_storage_type())
# l1.get_storage_type()  # another way to call using object, allowed for this method 

# static method( uses the @staticmethod decorator )

class laptop:
    storage_type= "ssd"

    def __init__(self, RAM, storage):
        self.RAM = RAM
        self.storage = storage
    
    def get_info(self):
        print(f'Laptop  has {self.RAM} RAM and {self.storage} {self.storage_type}')

    @staticmethod
    def get_discount(price,discount):
        final_price= price - (price * discount/100)
        print(f"After discount,final price is {final_price}")

l1 = laptop("16 gb","512 gb")

l1.get_discount(40_000,20)