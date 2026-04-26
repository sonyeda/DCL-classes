# class test :
#     def addition(self , b):
#         a = int (input("Enter the value of a :"))
#         # a =input("input (Enter the value:)")
#         # a1 = int(a)
# # or we can write this as 
#         c = a+b
#         # c = a1 +b 
#         print(c)

# t= test()
# t.addition(20)

# /type keyword is to find the data type  and the default value of input is string


# class Teat :

#     a = int (input ("Enter the value of a :"))
#     b= int(input("Enter the value of b:"))


#     def divide(self):

#         try:
#            c = Teat.a/Teat.b #RISKER LINE
#            print(c)
#         except ZeroDivisionError:
#             print("Please enter the valid number:")
#         except Exception:
#             print("if nothing works i will work ")


# t = Teat()
# t.divide()


# class Calculate :
#     def divide (self , a , b):
#         try :
#             c= a/b
#             print(c)
            
#             try:
#                 print("iam the outter block")
                
#             except ZeroDivisionError:
#                 print("denomitor cannot be zero")
#         except Exception:
#             print("all is well")

# a = Calculate()
# a.divide(2 , 0)
                    
# class Calculate :
#     def divide (self , a , b):
#         try :
#             print("iam the outter block")
            
            
#             try:
#                 c= a/b
#             print(c)
                
                
#             except ZeroDivisionError:
#                 print("denomitor cannot be zero")
#         except Exception:
#             print("all is well")

# a = Calculate()
# a.divide(2 , 0)


# class Calculate :
#     def divide(self ,a, b):
#         try :
#             a = int(input("Enter the value of of A:"))
#             try :
#                 c= a/b
#                 print(c)
#             except ZeroDivisionError:
#                 print ("wrong number")
#         except ValueError:
#             print("please enter any number")
# c= Calculate()
# c.divide(4)



# class CheckAge :
#     def checkage(self , age):
#         try :
#             if age < 18:
#                 raise ValueError("you are not eligible to vote")
#             else:
#                 print("you are eligible to vote")
#         except ValueError as e:
#             print(e)


class CheckAge :
    def checkAge (self , age):
        if age < 18
            print
