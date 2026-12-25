class BankAccount:
    def __init__(self, name, balance):
        self.name = name       # public attribute
      #  self._balance =  balance  # protected attribute (due to that underscore _)
                                  # for private attribute:- pur double underscore (__)
        self.__balance = balance # private - data mangling

    # to be apble to access private values in python, we use the getters and the setters functions
    def get_balance(self):  #getter
        return self.__balance
    
    def set_balance(self,newBalance):  #setter
        self.__balance = newBalance
acc1 = BankAccount("Rahul Kumar", 100_000)   

acc1.set_balance(200_000)
print(acc1.name, acc1.get_balance())

# another way to access private attribute--> acc1._classname__private attribute to be accessed)
print(acc1._BankAccount__balance)