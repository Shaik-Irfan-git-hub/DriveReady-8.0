class Payment:
    def pay(self,amount):
        
        if(not isinstance(amount,(int,float))):
            raise TypeError ("amount should be enter in int or float")

        if(amount<=0):
                raise ValueError ("Amount should be more than 0")
        print("Processing...")


    def __str__(self):
         return "Payment"