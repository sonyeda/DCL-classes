# class employee :
#     companyName = " DCL"

#     def __init__(self):
#         self.emp_id = None
#         self.emp_name = None

# print(employee.companyName)

# e1 = employee()
# print(e1.companyName)

# e1.companyName = "google"
# print(e1.companyName)
# print(employee.companyName)

# print ("****INVOKED FROM CLASS OBJECT*****"employee.companyName) 

# e1 = employee()
# print ("****INVOKED FROM CLASS OBJECT  ****"e1.companyName)

# e1.companyName = "google "
# print("*****INVOKED FROM OBJECT*****"e1.companyName)
# print(employee.companyName)


# class emplotee :
#     def __init__(self):
#         salary = 109456
#         print(salary)
#         print("**end***")
# e1 = emplotee()

# print ("OUTSIDE INIT NOT ACCESSABLE")



# class animal:
#     def eat ():
#         print ("all animals eat ")
# animal.eat()


# class test :
#     x= 10

#     def __init__(self):
#         pass

# t = test ()
# print("***object dictionary*****")
# print(t.__dict__)
# print(t.x)



# class bookmyshow :
#     def makepayment (self):
#         print("payment is succesfull")
# b = bookmyshow()
# print (b.__dict__)
# print (b.__class__)
# print (b.__class__.__dict__)
# print (b.__class__.__dict__["makepayment"])

# class bookmyshow :
#     def __init__(self):
#         self.movieName = None 
#         print(self)

#     def assignmoviename(self):
#         self.movieName = "drnd"
#         print(self)

# print ("******OBJECT 1 *****")
# b = bookmyshow ()
# print(b)
# print(b.movieName)
# b.movieName = "toxic"
# print(b.movieName)
# b.assignmoviename()
# print(b.movieName)


# print ("******OBJECT 2 *****")
# b = bookmyshow ()
# print(b)
# print(b.movieName)
# b.movieName = "nun"
# print(b.movieName)
# b.assignmoviename()
# print(b.movieName)


# class BookMyShow :
#     def makepayment(self, paymentType):
#         print(paymentType, "payment succesfull" )

# b = BookMyShow()
# b.makepayment("UPI")
# b.makepayment("cash")
# b.makepayment("credit card")



# class BookMyShow :
#     def makepayment(self, paymentType):
#         self.type = paymentType 
#         print(self.type, "payment succesfull" )

# b = BookMyShow()
# b.makepayment("UPI")
# b.makepayment("cash")
# b.makepayment("credit card")
# b.type 


# class SkyScanner :
#     def searchFlights(self , source , destination ):
#         noOfFlights = 1 
#         nameofAirlines  = "Indigo"
#         return "no of flights is " , noOfFlights, "and name of airlines is " , nameofAirlines
    
# s = SkyScanner()

# # option 1 of capturing data from return 
# flightInfo = s.searchFlights("banglore " , "bankok")
# print (flightInfo)

# ## option 1 of capturing data from return 
# print(s.searchFlights("banglore ", "hyd"))

# decorators 

# class test :

#     def verifyUser (func_name):
#         def wrapper_name(self):
#             print("verifying user . . .")
#             func_name(self)
#             print("user has completed the operation , logged out succesfully ")
#         return wrapper_name
    
#     @verifyUser
#     def startTest(self):
#         print("student has started the test ")

#     @verifyUser
#     def applyForHallTicket(self):
#         print("student has applied for hallTicket")

# t = test()
# t.applyForHallTicket()
# # t.startTest()







# def verifyUser(func_name):
#     def wrapper_name(self):
#         print("verifying the user ...")
#         func_name(self)
#         print("user has succesfully completed the login")
#         return wrapper_name
    
#     @verifyUser
#     def something(self):
#         print("user is writing the test ")

#     @verifyUser
#     def anything(self):
#         print("user complete the the test ")




# class calculator :
    
#      def add (self):
#         x = 23 
#         y = 34
#         z = x+y

#      def add(self ,a ,  b):
#          return (a+b)
     
#      def add(self , x , y):
#          a = x
#          b = y
#          c= a+b
#          print(c)
# c= calculator()
# c.add(12 , 34)

# class calculator:
    
#      def __init__(self):
#         self.RUN = 345

#         print("something")


#      # def __init__(self, name):
#      #     self.name = name
#      #     print ("dict onlytakes the latest parameter ")

# c = calculator()
    


# class Animal :
#     zoo = "city zoo"
#     def __init__(self):
#           self.species = "mammal"

#     def sleep (self):
#           print("animal is sleeping")

#     @classmethod
#     def eat(cls):
#          print ("animal is eating")

#     @staticmethod
#     def dance():
#          print("animal is dancing")

# class Dog(Animal):
#      def bark (self):
#           print ("dog is barking")


# d1 = Dog()

# d1.sleep()
# Dog.eat()
# Dog.dance()
# d1.bark()
# print(Dog.bark)
# print(d1.zoo)
          
     
# class Car :
    
#     def __init__(self):
#         self.name = "MG"

# class Windsor(Car):
#     pass

# w = Windsor()

# # print(w.__dict__)

# # print(Windsor.__mro__)
# # print(w.name)



# class Car :
     
#      def assignbrand (self):
#           self.name = "MG"

# class Windsor(Car):
#      pass

# w= Windsor()
# print("before", w.__dict__)
# w.assignbrand()
# print("after", w.__dict__)


# class Car :
#      def __init__(self):
#           self.no = 2024

#      def assignbrand (self):
#           self.name = "MG"

# class Windsor(Car):
#      pass

# w= Windsor()
# print("before", w.__dict__)
# w.assignbrand()
# print("after", w.__dict__)



# class Car :

#      def __init__(self):
#           self.no = 2024
     
#      def assignbrand (self):
#           self.name = "MG"

# class Windsor(Car):
#      def __init__(self):
#          self.enginecountry = "dgfjf"

# w= Windsor()
# print("before", w.__dict__)
# w.assignbrand()
# print("after", w.__dict__)



# access modifiers and their disadvantages 

class Test :
     def __init__(self):
          self.x = 10
          self.__y = 20

class RunTest :
     def run (self):
          test = Test()
          print("public variable x:" , test.x)
          print("private variable y:" , Test.__y)
          print("private variable:" , test._Test__y)

t=Test()
print(t.__dict__)

r= RunTest()
r.run()



         