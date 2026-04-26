class signin:
    def __init__(self, name , password):
        self.name = name
        self.password = password
    def sign_in(self):
        print("signing in with username", self.name , self.password)