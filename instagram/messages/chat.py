import login.signin as s 

class chat :
    si = s.signin('joy', 35634)
    def chat(self , sendMessage):
        chat.si.sign_in()
        print("message sent", sendMessage)

    def displayUserName(self):
        print("Displaying the user name" , chat.si. name)

c= chat()
c.chat("hello ")
c.displayUserName()