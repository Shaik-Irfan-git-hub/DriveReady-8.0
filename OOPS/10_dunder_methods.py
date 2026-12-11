class Product:
    def __init__(self,name,price):
        self.name=name
        self.price=price
    def __str__(self):
        return f"Product: {self.name} Price: ₹{self.price}"

    def __gt__(self, other):
        return self.price > other.price

    def __add__(self, other):
        return self.price+other.price

    
def main():
    p1 = Product("Laptop", 60000)
    p2 = Product("Phone", 40000)

    print(p1)
    print(p2)

    print("Is Laptop more expensive?", p1 > p2)

    total = p1 + p2
    print("Total price:", total)


if __name__ == "__main__":
    main()