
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






# MULTI LEVEL INHERITANCE
# class Animal :
#     def eat (self):
#         print ("all animals eat")

# class Dog(Animal):
#     def bark(self):
#         print("dog is barking")

# class BabyDog(Dog):
#     def weep(self):
#         print("baby dog is weeping")

# print("*******babydog properties*******")

# b= BabyDog()
# b.weep()
# b.bark()
# b.eat()


# print("*********dog properties***********")
# d = Dog()
# d.bark()
# d.eat()

# print("*********Animal properties********")
# a=Animal()
# a.eat()



# HERERICAL INHERITANCE
# class Animal :
#     def eat (self):
#         print ("all animals eat")

# class Dog(Animal):
#     def bark(self):
#         print("dog is barking")

# class Cat(Dog):
#     def weep(self):
#         print("cat is meow")

# print("*********dog properties***********")
# d = Dog()
# d.bark()
# d.eat()

# print("*********Animal properties********")
# a=Animal()
# a.eat()


# MULTIPLE INHERITANCE
# class Father :
#     def drive(self):
#         print("knows driving")

# class Mother :
#     def cook(self):
#         print("knows cooking")

# class Son(Father,Mother):
#     def play(self):
#         print("son is playing")
# s= Son()
# s.cook()
# s.drive()
# s.play()


# EXAMPLE2 FOR MULTIPLE INHERITANCE
# class Father :
#     def drive(self):
#         print("knows driving")

# class Mother :
#     def cook(self):
#         print("knows cooking")

#     def drive(self):
#         print("mother knows driving")


# class Son(Father,Mother):
#     def play(self):
#         print("son is playing")

# class daughter(Mother, Father):
#     def read(self):
#         print("daughter knows reading")
# s= Son()
# s.cook()
# s.drive()
# s.play()

# d= daughter()
# d.cook()
# d.drive()
# d.read()


# hybrid inheritance
# class Manager:
#     def display(self):
#         print ("manager is displaying")

# class SrDeveloper(Manager):
#     def run(self) :
#         print("running")

# class Teamlead(SrDeveloper):
#     def runner(self):
#         print("runner")

# class JrDeveloper(Teamlead, SrDeveloper):
#     def all(self):
#         print("everything")

# j= JrDeveloper()
# j.all()
# j.runner()
# j.run()

# t = Teamlead()
# t.runner()
# t.run()
# t.display()

# s= SrDeveloper()


