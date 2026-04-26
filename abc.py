# class Test :
#     def sum():
#         a = 10 
#         b = 20
#         return a+b
# # print(Test.sum())
#     x =sum()
#     def sun():
#         x = x+10
#         print(x)


class Test :
    def sum(func):
        def inner(self):
            print("this a inner function ")
            func(self)
        return inner
    
    @sum
    def sun(self):
        print("this a sum function")

    @sum
    def day(self):
        print("this a day function")

    @classmethod
    def revised(cls):
        print("this is a class method")

    @staticmethod
    def total():
        print("this is a static method")


t= Test()
t.sum()
t.sun()
t.day()
t.total()
t.revised()
