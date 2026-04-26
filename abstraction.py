# ABSTRACTION IS THE PROCESS OF PROVIBDIBG THE ONLY THE NECESSARY  INFORMATION TO THE USER BY AVODING THE UNNECESSAY INFORMATION 
# SIMPLE EXAMPLE
# from abc import ABC , abstractmethod

# @abstractmethod
# class Payment(ABC):
#     def makePayment (self, amount):
#         pass


# class CreditCardPayment(Payment):
#     def makePayment(self, amount):
#         print(f"the credit card payment is processing {amount}.. ")



# class UPI(Payment):
#     def makePayment(self, amount):
#         print(f"the UPI payment is processing {amount}.. ")

# c= CreditCardPayment()
# c.makePayment(200)

# u= UPI()
# u.makePayment(3000)


# in the above example we have created an abstract class Payment with an abstract method makePayment. The CreditCardPayment and UPI classes inherit from the Payment class and provide their own implementation of the makePayment method. This allows us to use the same interface (makePayment) to process payments through different methods (credit card and UPI) without worrying about the underlying implementation details.
# abstraction helps to hide the complexity of the system and provides a simple interface for the user to interact with. It allows us to focus on what the object does rather than how it does it, which can lead to better code organization and maintainability.
# abstraction can be achieved in Python using abstract base classes (ABCs) and the abc module, which provides a way to define abstract classes and methods. By using ABCs, we can enforce that certain methods must be implemented by any subclass, ensuring a consistent interface across different implementations.
# abstraction is a fundamental principle of object-oriented programming that promotes code reusability, modularity, and maintainability by hiding the internal details of an object and exposing only the necessary functionality to the user.
# abstraction can also be achieved through the use of interfaces, which define a contract for what methods a class must implement without providing any implementation details. This allows for greater flexibility and decoupling between different components of a system, as classes can implement multiple interfaces and interact with each other through those interfaces without needing to know about each other's internal workings.
# abstraction is a powerful tool for managing complexity in software development, as it allows us to break down complex systems into smaller, more manageable components that can be developed and maintained independently. By focusing on the essential features of an object and hiding the unnecessary details, we can create more efficient and effective code that is easier to understand and maintain over time.
# abstraction is not only limited to classes and objects but can also be applied to functions and modules. By abstracting away the implementation details of a function or module, we can create reusable code that can be easily integrated into different parts of a system without needing to understand the underlying logic. This promotes code reuse and helps to reduce duplication, making our codebase more efficient and easier to maintain.
# abstraction is a key concept in software design that allows us to create modular and maintainable code by hiding the complexity of the system and providing a simple interface for users to interact with. By using abstraction, we can focus on the essential features of an object or system while ignoring the unnecessary details, which can lead to better code organization and improved maintainability over time.
# abstraction is a fundamental principle of object-oriented programming that promotes code reusability, modularity, and maintainability by hiding the internal details of an object and exposing only the necessary functionality to the user. By using abstraction, we can create more efficient and effective code that is easier to understand and maintain over time.



# IMPORTANT NOTE ABOUT ABSTRACTION 
# 1. ANY CLASS inheriting from an abstract class must implement all the abstract methods defined in the abstract class, otherwise it will raise a TypeError when trying to instantiate the subclass.
# 2. Abstract classes cannot be instantiated directly, meaning you cannot create an object of an abstract class. Instead, you must create a subclass that implements the abstract methods and then instantiate that subclass.
# 3. Abstract classes can also contain concrete methods (methods with an implementation) in addition to abstract methods. Subclasses can choose to override these concrete methods if needed, but they are not required to do so.
# 4. Abstract classes can be used to define a common interface for a group of related classes, allowing for polymorphism and code reuse. This promotes a more modular and maintainable codebase by enforcing a consistent structure across different implementations of the same interface.     


# 1.any class inheriting  the abstract class must override all the abstract methods defined in the abstract class, otherwise it will raise a TypeError when trying to instantiate the subclass.
# 2.abstract class can have both abstract methods (methods without implementation) and concrete methods (methods with implementation). Subclasses must implement all abstract methods, but they can choose to override concrete methods if needed.
# 4.an abstract class can have number of concrete methods that provide common functionality to all subclasses, while still enforcing the implementation of specific abstract methods that are unique to each subclass. This allows for code reuse and promotes a more modular and maintainable codebase by providing a clear structure for how different classes should interact with each other.

