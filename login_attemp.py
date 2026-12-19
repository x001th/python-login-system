import time
data =[]
class App():


    def add_user(self,username,password):
        for user in data:
            if user["username"] == username:
                print("Username already exists!")
                return
        id_user ={"username":username,"password":password}
        data.append(id_user)
        print("user added")
        print(f"\nwellcome {username}.")
    def login(self):
       self.attemp = 0
       while(True):
            found = False
            username = input("enter username: ")
            password = input("enter password: ")

            for user in data:
              if user["username"] == username:
                found = True

                if user["password"] == password:
                    print("Login successful!")
                    print(f"Welcome {username}")
                    self.attemp = 0
                    return
                else:
                    print("Wrong username or password")
                    self.attemp += 1
                break
            if not found:
                print("Username does not exist!")
                self.attemp += 1

            if self.attemp == 5:
                print("Too many attempts!")
                print("Wait 10 seconds...")
                time.sleep(10)
                self.attemp = 0
may_app =App()
while True:

     print("==================================================")
     print("1.register user")
     print("2.login user")
     print("3.exit")
     print("===================================================")
     choise = input("enter your choice: ")
     match choise:
       case "1":
           username = input("enter username: ")
           password = input("enter password: ")
           may_app.add_user(username,password)
       case "2":
           may_app.login()
       case "3":
           print("good bye")
           break
       case _:
           print("Invalid choice!")