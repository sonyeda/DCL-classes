class VEGA :
    Discount = 0.30
    
    def __init__(self):
        self.gstn = None
        self.location = None

    def calculate_price (self ,name ,  original_price):
        discount_price = original_price - ( original_price * VEGA.Discount)
        print(f"{name} finalprice :{discount_price}")

    @classmethod
    def revisedDiscount (cls , newDiscount):
        cls.Discount = newDiscount

print("PRICE WITH DEFAULT DISCOUNT")
d1 = VEGA()
d1.gstn = 5468768 
d1.location = "hyd"
print(d1.gstn)
print(d1.location)
d1.calculate_price("sony" , 5000)


# d2.gstn(34546768)
d2 = VEGA()
d2.calculate_price ("roma" , 2000)

VEGA.revisedDiscount(0.20)

d1.calculate_price("cooker" , 3000)
d2.calculate_price("mixer" , 8000)

