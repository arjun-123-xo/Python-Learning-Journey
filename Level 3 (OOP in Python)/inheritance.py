''' Create one program in that one old and one is Old + new feature
    one shop in which 3 section and 
    now add one new section for another shop with contain 
    old shop feature

'''

class Oldshop:
    def __init__(self,name,product_1,product_2):
        self.shop_name=name
        self.product_1=product_1
        self.product_2=product_2
    def display(self):
        print(f"My shop name :{self.shop_name} and in my shop two product's are there 1){self.product_1} 2) {self.product_2}")

a=Oldshop("Arjun VR ","Air VR","Physical VR")

# New shop want to add wire VR so how he add 

class Newshop(Oldshop):
    def __init__(self,name,product_1,product_2,product_3):

     super().__init__(name, product_1, product_2)
     self.product_3 = product_3
    
    def display(self):
        super().display()
        print("New Product:", self.product_3)

    # new shop
b = Newshop("Arjun VR New", "Air VR", "Physical VR", "Wire VR")



print("----- OLD SHOP -----")
a.display()

print("\n----- NEW SHOP -----")
b.display()


