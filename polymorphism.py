class Test :
    def __init__(self):
        self.x = 10 
        self.__y = 20

class RunTest :
    def run(self):
        test = Test()
        print("public variable x:", test.x) # 10
        print("private variable __y:", test._Test__y) # AttributeError: 'Test' object has no attribute '__y'

t=RunTest()
t.run()

# in polymorphism we can access the private variable by using the name mangling technique, which involves prefixing the variable name with _ClassName. This allows us to access the private variable from outside the class, but it is generally not recommended as it breaks encapsulation and can lead to maintenance issues.
# the correct way to view the internal dictionary of an object is to use the __dict__ attribute, which provides a dictionary representation of the object's attributes and their values. This allows us to see all the attributes of the object, including private variables, without directly accessing them.
# the __dict__ attribute is a built-in attribute of Python objects that stores the object's attributes and their values in a dictionary format. It allows us to view and manipulate the attributes of an object dynamically, which can be useful for debugging and introspection purposes. However, it is important to note that accessing private variables directly through name mangling or using __dict__ should be done with caution, as it can lead to unintended consequences and break the encapsulation principle of object-oriented programming.


# class Test:
#     def __init__(self):
#         self.x = 10 
#         self.__y = 20

# class RunTest:
#     def run(self):
#         test = Test()
#         print("public variable x:", test.x)
#         # Accessing the mangled variable using _ClassName__variable
#         print("private variable __y (via mangling):", test._Test__y)

# t = RunTest()
# t.run()

# # Correct way to view the internal dictionary of an object
# print("Internal dictionary:", Test().__dict__)
