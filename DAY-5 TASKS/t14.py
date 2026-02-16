class Login:
    def authenticate(self,user,pwd):
        if user=="admin" and pwd=="123":
            print("Success")
        else:
            print("Fail")
