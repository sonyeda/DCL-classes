# ENCAPSULATION
# class ATM:

#     def __init__(self):
#         self.__balance = 1000

#     def getbalance (self):
#         return self.__balance
    
#     def deposit(self , amount):
#         if amount >0:
#             self.__balance = self.__balance+amount
#             # self.__balance =+ amount
#             print("Deposit succesful. current balance:" , self.getbalance())
#         else:
#             print("invalid transaction")

#     def withdrawl(self , amount):
#         if amount >=0 and amount <= self.__balance:
#             self.__balance = self.__balance+amount
#             # self.__balance =+ amount
#             print("withdrawl succesful. current balance:" , self.getbalance())
#         else:
#             print("invalid transaction")

# a= ATM()
# print("*******Inital balance********")
# print(a.getbalance())
# print("******deposit balance********")
# print(a.deposit(4))
# print("******withdrawal balance*****")
# print(a.withdrawl(45))
 


class Student :

    def __init__(self):
        self.sID = 10
        self.__sMarks = 20

    def getsMarks(self):
        return self.__sMarks
    
    def setsMarks(self, marks):
        if marks >= 0 and marks <= 100:
            self.__sMarks = marks
            print("marks updated succesfully . Current marks:" , self.getsMarks())
        else:
            print("Invalid marks")

class Teacher :

    # pass by reference
    def modifyMarks(self , student , marks):
        student.setsMarks(marks)

s = Student()
print("*****iInital marks****")
print(s.getsMarks())

t= Teacher()
print("*********modify marks******")
t.modifyMarks(s, 89)