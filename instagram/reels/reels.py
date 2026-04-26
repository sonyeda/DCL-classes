import login.signin as s
class reels:
    def create_reels(self, content):
        si = s.signin('raj' , 12344)
        # class name signIn

        si.sign_in()# function name is sign in 
        print ("creating a new reels with the content :" , content)
    
    def share_reels(self, reels_id):
        print("sharing new reels with ID" , reels_id)

reel = reels()
reel.create_reels("my reels content")
reel.share_reels(123)
