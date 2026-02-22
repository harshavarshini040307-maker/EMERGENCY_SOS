class Product:
    def __init__(self,name,price):
        self.name=name
        self.price=price

class Cart(Product):
    def __init__(self,name,price,discount):
        super().__init__(name,price)
        self.discount=discount
        self.items=[]
  
    def add_items(self,item):
        self.items.append(item)

    def show_details(self):
        for item in self.items:
            print(f"\nProduct:{self.name},Price:{self.price},discount:{self.discount}%")

    def calculate_discount(self):
        return(self.discount/100)*self.price

    def total(self):
        total_price=0
        for item in self.items:
            total_price+=item.price
        discount_amount=(self.discount/100)*self.price
        return total_price-discount_amount

    def display_price(self):
        final_price=self.total()
        for item in self.items:
            print(f"\nProduct:{self.name},Price:{final_price}")

P1=Cart("APPLE MOBILE",100000,20)
P1.display_price()
P2=Cart("REDMI NOTE 6",20000,10)
P2.display_price()
P3=Cart("ONEPLUS NORD 5",80000,30)
P3.display_price()
