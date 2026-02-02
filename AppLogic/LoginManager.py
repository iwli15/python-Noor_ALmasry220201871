def __init__(self):
    self.username = "admin"
    self.password = "1234"

def login(self, input_username, input_password): 
     if input_username == self.username and input_password == self.password:
        return True
    else:
        return False