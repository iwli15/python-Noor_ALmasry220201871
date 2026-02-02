def __init__(self):
    self.loginManager = LoginManager()
def showLogin(self):
    print("=== Login Screen ===")


    username = input("Enter username: ")
    password = input("Enter password: ")
    result = self.loginManager.login(username, password)

    if result: 
         print("Login successful")
    else:
        print("Login failed")
